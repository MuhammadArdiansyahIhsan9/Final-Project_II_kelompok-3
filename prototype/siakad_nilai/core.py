"""State machine status nilai, log audit append-only, event bus, cache, RBAC."""
import hashlib, json, time
from . import rules

# status nilai (ADR-003)
DRAFT, DIAJUKAN, DISAHKAN, SANGGAHAN, DIREVISI = "Draft", "Diajukan", "Disahkan", "Dalam Sanggahan", "Direvisi"
TRANSISI = {  # (status_awal, aksi) -> (status_baru, peran_yang_boleh)
    (DRAFT, "ajukan"): (DIAJUKAN, {"dosen"}),
    (DIAJUKAN, "sahkan"): (DISAHKAN, {"kaprodi"}),
    (DIAJUKAN, "tolak"): (DRAFT, {"kaprodi"}),
    (DISAHKAN, "sanggah"): (SANGGAHAN, {"mahasiswa"}),
    (SANGGAHAN, "revisi"): (DIREVISI, {"dosen"}),
    (DIREVISI, "sahkan"): (DISAHKAN, {"kaprodi"}),
    (SANGGAHAN, "tolak_sanggahan"): (DISAHKAN, {"kaprodi"}),
}

class Ditolak(Exception): pass

class LogAudit:
    """Append-only; setiap catatan memuat hash catatan sebelumnya (deteksi pengubahan)."""
    def __init__(self): self._e = []
    def tambah(self, **f):
        prev = self._e[-1]["hash"] if self._e else "0"
        body = json.dumps(f, sort_keys=True)
        self._e.append({**f, "hash": hashlib.sha256((prev + body).encode()).hexdigest()})
    def __len__(self): return len(self._e)
    def verifikasi(self):
        prev = "0"
        for e in self._e:
            f = {k: v for k, v in e.items() if k != "hash"}
            if e["hash"] != hashlib.sha256((prev + json.dumps(f, sort_keys=True)).encode()).hexdigest(): return False
            prev = e["hash"]
        return True

class EventBus:
    def __init__(self): self._s = {}
    def subscribe(self, topik, fn): self._s.setdefault(topik, []).append(fn)
    def publish(self, topik, data):
        for fn in self._s.get(topik, []): fn(data)

class Cache:
    def __init__(self, ttl, clock=time.monotonic): self.ttl, self.clock, self.d, self.hit, self.miss = ttl, clock, {}, 0, 0
    def get(self, k):
        v = self.d.get(k)
        if v and self.clock() - v[1] < self.ttl: self.hit += 1; return v[0]
        self.miss += 1
    def put(self, k, val): self.d[k] = (val, self.clock())
    def invalidate(self, k): self.d.pop(k, None)

class DatabaseAkademik:
    """Sumber data tunggal. nilai[(npm, mk)] = dict(komponen, status)."""
    def __init__(self): self.nilai = {}

class ModulNilai:
    """Pemilik state machine; satu-satunya jalur penulisan nilai (ADR-003)."""
    def __init__(self, db, audit, bus, clock=time.monotonic):
        self.db, self.audit, self.bus, self.clock = db, audit, bus, clock
    def input_nilai(self, aktor, peran, npm, mk, komponen):
        if peran != "dosen": raise Ditolak("hanya dosen")
        cur = self.db.nilai.get((npm, mk))
        if cur and cur["status"] not in (DRAFT, DIREVISI, SANGGAHAN):
            raise Ditolak("nilai terkunci")
        status = cur["status"] if cur else DRAFT
        if status == SANGGAHAN: raise Ditolak("revisi lewat aksi 'revisi'")
        self._tulis(aktor, npm, mk, komponen, status, "input")
    def aksi(self, aktor, peran, npm, mk, aksi, alasan=""):
        cur = self.db.nilai.get((npm, mk))
        if not cur: raise Ditolak("nilai tidak ada")
        kunci = (cur["status"], aksi)
        if kunci not in TRANSISI: raise Ditolak(f"transisi {kunci} tidak valid")
        baru, boleh = TRANSISI[kunci]
        if peran not in boleh: raise Ditolak("peran tidak berwenang")
        self._tulis(aktor, npm, mk, cur["komponen"], baru, aksi, alasan, lama=cur["status"])
        if baru == DISAHKAN: self.bus.publish("NilaiDiperbarui", {"npm": npm, "mk": mk, "t": self.clock()})
    def _tulis(self, aktor, npm, mk, komponen, status, aksi, alasan="", lama=None):
        lama_nilai = self.db.nilai.get((npm, mk), {}).get("komponen")
        self.db.nilai[(npm, mk)] = {"komponen": dict(komponen), "status": status}
        self.audit.tambah(aktor=aktor, npm=npm, mk=mk, aksi=aksi, status_lama=lama, status_baru=status,
                          nilai_lama=lama_nilai, nilai_baru=dict(komponen), alasan=alasan)

class Penyaji:
    """Modul KHS dan Modul Transkrip: baca dari cache, jika miss dari Database Akademik."""
    def __init__(self, db, cache, latensi_db=None): self.db, self.cache, self.latensi_db = db, cache, latensi_db
    def _baca(self, jenis, npm):
        k = (jenis, npm)
        v = self.cache.get(k)
        if v is not None: return v
        if self.latensi_db: self.latensi_db()
        v = {mk: rules.huruf_bobot(rules.nilai_akhir(n["komponen"]))
             for (p, mk), n in self.db.nilai.items() if p == npm and n["status"] in (DISAHKAN,)}
        self.cache.put(k, v); return v
    def khs(self, npm): return self._baca("khs", npm)
    def transkrip(self, npm): return self._baca("transkrip", npm)

def pasang(db, audit, bus, cache):
    bus.subscribe("NilaiDiperbarui", lambda e: [cache.invalidate((j, e["npm"])) for j in ("khs", "transkrip")])
