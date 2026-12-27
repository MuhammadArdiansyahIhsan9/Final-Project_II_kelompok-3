BAB V

# Evaluasi arsitektur

## 5.1 Evaluasi arsitektur (ATAM/SAAM)

| **Aspek**         | **Isian**                                                                                                                                                                      |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Metode dan alasan | ATAM ringkas \[8\], dilakukan internal oleh kelompok tanpa peserta eksternal; dipilih karena mengevaluasi trade-off dan sensitivitas terhadap skenario QA. SAAM tidak dipakai. |
| Ruang lingkup     | Skenario QA-01..QA-04 terhadap arsitektur iterasi 1–4.                                                                                                                         |
| Peserta / tanggal | Kelompok 03 (evaluasi mandiri); 27 Desember 2026. Tidak ada evaluator eksternal.                                                                                               |
| Artefak desain    | Gambar 4.2–4.15; ADR-001..ADR-003 (diterima) dan ADR-004 (diusulkan); prototipe dan hasil uji.                                                                                 |

### Analisis skenario

| **Skenario** | **Pendekatan**                                    | **Sensitivitas / trade-off**                                                                         | **Risiko / non-risiko**                                                                                    |
|--------------|---------------------------------------------------|------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| QA-01        | State machine + Log Audit append-only (ADR-003)   | Sensitivitas: semua penulisan harus lewat Modul Pengesahan. Trade-off: biaya tulis audit pada QA-03. | Risiko: penegakan di basis data belum dirancang. Non-risiko: transisi diuji.                               |
| QA-02        | Event Bus + invalidasi cache (ADR-002)            | Sensitivitas: keandalan event. Trade-off: kompleksitas aliran tidak langsung.                        | Risiko: event hilang pada kegagalan proses. Non-risiko: sumber data tunggal.                               |
| QA-03        | Cache-aside (ADR-002)                             | Sensitivitas: cache hit ratio dan pemanasan cache. Trade-off: memori dan kesegaran data.             | Risiko: cold start melampaui p95 2 s (U3). Non-risiko: p95 sangat rendah saat cache hangat.                |
| QA-04        | Modul aturan terisolasi dan batas modul (ADR-001) | Sensitivitas: kedisiplinan batas modul. Trade-off: skala tidak independen.                           | Risiko: waktu modifikasi manusia belum diukur. Non-risiko: perubahan tersentuh satu berkas pada prototipe. |

### Bukti dan hasil per skenario

| **ID** | **Target**                                             | **Metode & bukti**                                                       | **Hasil / status**                                                                                                                                                                                                     | **Tindak lanjut**                   |
|--------|--------------------------------------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| QA-01  | 100% perubahan tercatat; 0 perubahan tanpa persetujuan | Prototipe U1: 2000 operasi acak (peran/aksi acak)                        | 154 diterima = 154 catatan audit (100%); 0 perubahan terkunci lolos; rantai hash valid: True. Terpenuhi (prototipe).                                                                                                   | Uji penegakan di basis data nyata   |
| QA-02  | Selisih ≤60 s; keberhasilan ≥99%                       | Prototipe U2: 500 pengesahan ulang; jam virtual                          | Dengan event 0 s; hanya-TTL 60 s (sama dengan TTL). Waktu dinding rata-rata 0.026 ms (dalam proses). Terpenuhi (prototipe).                                                                                            | Ukur dengan jaringan dan replika    |
| QA-03  | p95 ≤2 s; galat ≤1%; cache hit ≥90%                    | Prototipe U3: 2000 pengguna serentak; basis data simulasi 20 ms, pool 20 | Cold (5 permintaan/pengguna): p95 2.10 s, hit 60%. Cold (10 permintaan): p95 2.05 s, hit 80%. Cache hangat: p95 0.00 s, hit 100%. Tanpa cache: p95 2.11 s. Galat 0%. Belum terpenuhi saat cold; terpenuhi saat hangat. | Pemanasan cache; uji pada data riil |
| QA-04  | ≤4 jam; 0 modul lain; 100% regresi lulus               | Prototipe U4: ubah batas nilai A (85→80)                                 | 1 berkas berubah (siakad_nilai/rules.py), 0 modul lain, regresi lulus: ya. Waktu manusia tidak diukur. Sebagian.                                                                                                       | Ukur waktu pada percobaan nyata     |

Keterbatasan evaluasi: (1) seluruh hasil berasal dari prototipe dengan data simulasi dan proses tunggal, bukan dari SIAKAD UMI; (2) latensi basis data 20 ms, pool 20, dan beban 2.000 pengguna serentak adalah asumsi; (3) evaluasi dilakukan internal tanpa pemangku kepentingan eksternal; (4) angka waktu pada wawancara adalah pernyataan responden. Mitigasi: hasil dilaporkan apa adanya, termasuk target yang belum tercapai (QA-03 cold start), dan kode serta hasil mentah disimpan di /prototype dan /prototype/hasil pada repository.

## 5.2 Architecture Decision Record (ADR)

| **Aspek**          | **Isian**                                                                                                                                                          |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Judul dan nomor    | ADR-003: State machine status nilai dan Log Audit Nilai append-only                                                                                                |
| Status dan tanggal | Diterima (11 November 2026, UTS); diperbarui 27 Desember 2026 dengan hasil prototipe                                                                               |
| Konteks            | Perubahan nilai saat ini lewat berita acara dan operator; riwayat sebagian manual (R-S). QA-01 menuntut 100% perubahan tercatat dan 0 perubahan tanpa persetujuan. |
| Alternatif         | A. Kolom status + trigger basis data. B. State machine di modul + log append-only. C. Event sourcing penuh.                                                        |
| Keputusan          | Pilih B: Modul Pengesahan Nilai memiliki state machine dan menjadi satu-satunya jalur tulis; Log Audit Nilai append-only dengan rantai hash.                       |
| Rasional           | Transisi eksplisit dan dapat diuji; audit lengkap. Prototipe U1: 154 catatan untuk 154 perubahan diterima.                                                         |
| Konsekuensi        | Positif: jejak audit andal. Negatif: modul lain tidak boleh menulis nilai; biaya tulis audit; penegakan di basis data masih perlu dirancang.                       |
| Rujukan            | Lampiran A; repository /adr; QA-01; Gambar 3.2 dan 4.9                                                                                                             |

## 5.3 Pelacakan driver ke keputusan

| **Driver**          | **Iterasi** | **Keputusan / ADR**          | **Diagram**          | **Evaluasi / status**                                  |
|---------------------|-------------|------------------------------|----------------------|--------------------------------------------------------|
| QA-01 (utama)       | 2           | ADR-003, ADR-004 (diusulkan) | Gambar 3.2, 4.4, 4.9 | Terpenuhi (prototipe U1)                               |
| QA-02               | 3           | ADR-002                      | Gambar 3.3, 4.7      | Terpenuhi (prototipe U2)                               |
| QA-03 (utama)       | 3           | ADR-002                      | Gambar 3.3, 4.10     | Belum (cold) / terpenuhi (hangat) – U3                 |
| QA-04               | 1, 4        | ADR-001                      | Gambar 3.1, 3.4, 4.6 | Sebagian (U4)                                          |
| UC-01..UC-03, UC-09 | 2           | ADR-003                      | Gambar 4.3, 4.9      | Dirancang                                              |
| UC-04, UC-05        | 3           | ADR-002                      | Gambar 4.5, 4.7      | Dirancang                                              |
| UC-06..UC-08        | 4           | ADR-002, ADR-003             | Gambar 4.7b, 4.8     | Dirancang                                              |
| CON-01              | 1           | ADR-001                      | Gambar 4.1, 4.10     | Terpenuhi (desain)                                     |
| CON-02..CON-05      | 1, 2        | ADR-001, ADR-003, ADR-004    | Gambar 4.1, 4.9      | Dirancang / dipatuhi                                   |
| CRN-01..CRN-05      | 2–4         | ADR-002, ADR-003, ADR-004    | Gambar 3.2–3.4, 4.5  | Sebagian (CRN-05 integrasi Gamelan belum diverifikasi) |
