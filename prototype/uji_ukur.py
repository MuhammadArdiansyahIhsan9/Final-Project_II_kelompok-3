"""Pengukuran prototipe (data simulasi). Jalankan: python3 uji_ukur.py -> hasil/hasil_uji.json"""
import asyncio, json, random, statistics, time, platform, sys
from siakad_nilai.core import *
random.seed(2026)
K = lambda: {"tugas": random.randint(50, 100), "uts": random.randint(50, 100), "uas": random.randint(50, 100)}
def sistem(ttl=60, clock=time.monotonic, event=True):
    db, au, bus, ca = DatabaseAkademik(), LogAudit(), EventBus(), Cache(ttl, clock)
    if event: pasang(db, au, bus, ca)
    return db, au, ca, ModulNilai(db, au, bus, clock), Penyaji(db, ca)

# ---- U1: kelengkapan audit & 0 perubahan tanpa persetujuan (QA-01)
def u1(n=2000):
    db, au, ca, m, p = sistem(); diterima = ditolak = bypass = 0
    peran = ["dosen", "kaprodi", "mahasiswa", "operator"]
    aksi_all = ["ajukan", "sahkan", "tolak", "sanggah", "revisi", "tolak_sanggahan"]
    keys = [(f"N{i}", "MK") for i in range(200)]
    for _ in range(n):
        npm, mk = random.choice(keys); r = random.choice(peran)
        sebelum = dict(db.nilai.get((npm, mk), {}).get("komponen") or {}); st0 = db.nilai.get((npm, mk), {}).get("status")
        try:
            if random.random() < 0.3: m.input_nilai("u", r, npm, mk, K())
            else: m.aksi("u", r, npm, mk, random.choice(aksi_all))
            diterima += 1
        except Ditolak: ditolak += 1
        # percobaan ubah nilai pada status terkunci oleh dosen (harus ditolak)
        if st0 == DISAHKAN:
            try: m.input_nilai("u", "dosen", npm, mk, K()); bypass += 1
            except Ditolak: pass
    return dict(operasi=n, diterima=diterima, ditolak=ditolak, entri_audit=len(au), cakupan_audit_pct=round(100*len(au)/diterima, 2),
                perubahan_nilai_terkunci_lolos=bypass, rantai_hash_valid=au.verifikasi())

# ---- U2: sinkronisasi KHS/transkrip (QA-02): event vs hanya-TTL, jam virtual
def u2(n=500):
    out = {}
    for nama, ev in (("dengan_event_invalidasi", True), ("hanya_TTL_60s", False)):
        t = [0.0]; clock = lambda: t[0]
        db, au, ca, m, p = sistem(60, clock, ev); selisih = []; wall = []
        for i in range(n):
            npm = f"N{i}"; m.input_nilai("d", "dosen", npm, "MK", {"tugas": 60, "uts": 60, "uas": 60}); m.aksi("d", "dosen", npm, "MK", "ajukan"); m.aksi("k", "kaprodi", npm, "MK", "sahkan")
            p.khs(npm); p.transkrip(npm)                       # cache terisi nilai lama (C)
            m.aksi("m", "mahasiswa", npm, "MK", "sanggah")  # status sanggahan
            db.nilai[(npm, "MK")]["komponen"] = {"tugas": 95, "uts": 95, "uas": 95}  # dosen merevisi (disederhanakan)
            m.aksi("d", "dosen", npm, "MK", "revisi"); w0 = time.perf_counter(); t0 = t[0]
            m.aksi("k", "kaprodi", npm, "MK", "sahkan")          # pengesahan ulang -> event
            tunggu = 0.0
            while p.khs(npm)["MK"][0] != "A" or p.transkrip(npm)["MK"][0] != "A":
                t[0] += 1.0; tunggu += 1.0                       # jam virtual maju 1 s
            selisih.append(tunggu); wall.append((time.perf_counter() - w0) * 1000)
        out[nama] = dict(n=n, selisih_virtual_s_maks=max(selisih), selisih_virtual_s_rata2=round(statistics.mean(selisih), 2),
                         selisih_virtual_s_p95=sorted(selisih)[int(.95*n)-1], waktu_dinding_ms_rata2=round(statistics.mean(wall), 4))
    return out

# ---- U3: beban 2.000 pengguna serentak (QA-03), latensi DB simulasi 20 ms, pool 20 koneksi
async def u3(user=2000, req_per_user=5, cache_on=True, warm=False, lat=0.020, pool=20):
    db, au, ca, m, p = sistem(60)
    for i in range(user):
        np_ = f"N{i}"
        for mk in ("A", "B", "C", "D", "E"):
            db.nilai[(np_, mk)] = {"komponen": K(), "status": DISAHKAN}
    sem = asyncio.Semaphore(pool)
    class P(Penyaji):
        async def baca(self, jenis, npm):
            k = (jenis, npm); v = self.cache.get(k) if cache_on else None
            if v is not None: return v
            async with sem: await asyncio.sleep(lat)
            v = {mk: rules_h(n) for (q, mk), n in self.db.nilai.items() if q == npm}  # noqa
            if cache_on: self.cache.put(k, v)
            return v
    from siakad_nilai import rules
    rules_h = lambda n: rules.huruf_bobot(rules.nilai_akhir(n["komponen"]))
    # indeks per-npm agar simulasi tidak memindai seluruh dict
    idx = {}
    for (q, mk), n in db.nilai.items(): idx.setdefault(q, {})[mk] = n
    class P2(P):
        async def baca(self, jenis, npm):
            k = (jenis, npm); v = self.cache.get(k) if cache_on else None
            if v is not None: return v
            async with sem: await asyncio.sleep(lat)
            v = {mk: rules_h(n) for mk, n in idx[npm].items()}
            if cache_on: self.cache.put(k, v)
            return v
    ps = P2(db, ca); lat_list = []; err = [0]
    if warm:
        await asyncio.gather(*(ps.baca(j, f"N{i}") for i in range(user) for j in ("khs", "transkrip")))
        ca.hit = ca.miss = 0
    async def pengguna(i):
        await asyncio.sleep(random.random() * 0.2)               # tiba dalam jendela 200 ms
        for r in range(req_per_user):
            t0 = time.perf_counter()
            try: await asyncio.wait_for(ps.baca("khs" if r % 2 == 0 else "transkrip", f"N{i}"), 10)
            except Exception: err[0] += 1
            lat_list.append(time.perf_counter() - t0)
    t0 = time.perf_counter(); await asyncio.gather(*(pengguna(i) for i in range(user))); total = time.perf_counter() - t0
    lat_list.sort(); n = len(lat_list); tot = ca.hit + ca.miss
    return dict(pengguna_serentak=user, permintaan=n, p50_s=round(lat_list[n//2], 3), p95_s=round(lat_list[int(.95*n)-1], 3),
                maks_s=round(lat_list[-1], 3), galat_pct=round(100*err[0]/n, 2),
                cache_hit_pct=round(100*ca.hit/tot, 1) if tot else None, durasi_total_s=round(total, 2))

# ---- U4: modifiability (QA-04): ubah SKALA, hitung berkas berubah + jalankan uji regresi
def u4():
    import subprocess, shutil, tempfile, os, filecmp
    tmp = tempfile.mkdtemp(); dst = os.path.join(tmp, "p"); shutil.copytree(".", dst, ignore=shutil.ignore_patterns("hasil", "__pycache__"))
    f = os.path.join(dst, "siakad_nilai", "rules.py"); s = open(f).read()
    open(f, "w").write(s.replace('(85, "A", 4.0)', '(80, "A", 4.0)').replace('"uas": 0.5', '"uas": 0.5'))
    ubah = []
    for root, _, files in os.walk("siakad_nilai"):
        for x in files:
            if x.endswith(".py") and not filecmp.cmp(os.path.join(root, x), os.path.join(dst, root, x), shallow=False): ubah.append(os.path.join(root, x))
    t0 = time.perf_counter(); r = subprocess.run([sys.executable, "uji_unit.py"], cwd=dst, capture_output=True, text=True); d = time.perf_counter() - t0
    return dict(perubahan="batas nilai A 85 -> 80 pada rules.py", berkas_berubah=ubah, modul_lain_berubah=len(ubah) - 1,
                uji_regresi_lulus=r.returncode == 0, durasi_uji_otomatis_s=round(d, 2), catatan="waktu kerja manusia (target <=4 jam) tidak diukur")

if __name__ == "__main__":
    hasil = {"lingkungan": dict(python=platform.python_version(), os=platform.platform(), catatan="data simulasi, in-process, latensi DB simulasi 20 ms/pool 20; BUKAN pengukuran SIAKAD UMI"),
             "U1_audit": u1(), "U2_sinkronisasi": u2(),
             "U3_beban_dingin": asyncio.run(u3(req_per_user=5)),
             "U3_beban_dingin_10req": asyncio.run(u3(req_per_user=10)),
             "U3_beban_cache_hangat": asyncio.run(u3(req_per_user=5, warm=True)),
             "U3_pembanding_tanpa_cache": asyncio.run(u3(req_per_user=5, cache_on=False)),
             "U4_modifiability": u4()}
    json.dump(hasil, open("hasil/hasil_uji.json", "w"), indent=2, ensure_ascii=False); print(json.dumps(hasil, indent=1, ensure_ascii=False))
