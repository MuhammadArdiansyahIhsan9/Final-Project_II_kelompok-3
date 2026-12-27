BAB VI

# Penutup

## 6.1 Kesimpulan dan rekomendasi

Rancangan arsitektur layanan nilai SIAKAD yang diusulkan (modular monolith berlapis dengan state machine, log audit append-only, Event Bus Internal, dan cache) menjawab keempat driver utama pada prototipe: audit 100% tanpa perubahan terkunci yang lolos (QA-01), selisih sinkronisasi 0 detik dengan event dibandingkan 60 detik hanya-TTL (QA-02), perubahan aturan terisolasi pada satu berkas (QA-04). Satu target belum tercapai: QA-03 saat cache dingin (p95 2.10 s, hit 60%) dan baru tercapai saat cache hangat (p95 0.00 s). Semua angka berasal dari prototipe dan data simulasi, bukan SIAKAD UMI.

Rekomendasi: (1) memanaskan cache setelah pengesahan massal dan sebelum masa KRS; (2) mengukur kondisi SIAKAD sebenarnya (jumlah pengguna puncak, latensi basis data) sebelum menetapkan target; (3) merancang penegakan append-only di tingkat basis data; (4) memutuskan ADR-004 (otorisasi sisi server); (5) mengonfirmasi bentuk integrasi dengan Gamelan ERP dan layanan notifikasi.
