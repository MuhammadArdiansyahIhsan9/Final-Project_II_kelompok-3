BAB II / LANGKAH 1 ADD

# Driver arsitektur

## 2.1 Kebutuhan fungsional utama (Primary Functionality)

| **ID** | **Use case**                                  | **Deskripsi**                                                                                                                                                                  | **Alasan arsitektural**                                |
|--------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| UC-01  | Input nilai                                   | Dosen mengisi komponen nilai mata kuliah (status Draft). \[Usulan; proses saat ini: sebagian teramati di sisi mahasiswa\]                                                      | Memulai state machine status nilai; dasar QA-01        |
| UC-02  | Ajukan nilai                                  | Dosen mengajukan nilai (Draft → Diajukan). \[Usulan\]                                                                                                                          | Transisi status dan hak akses (RBAC)                   |
| UC-03  | Sahkan nilai                                  | Kaprodi mengesahkan nilai (Diajukan → Disahkan, terkunci) dan memicu pencatatan audit. \[Usulan; saat ini disahkan lewat prosedur berita acara\]                               | QA-01 integritas; memicu event NilaiDiperbarui         |
| UC-04  | Lihat KHS                                     | Mahasiswa melihat KHS per tahun akademik dan semester. \[Fakta – tangkapan layar\]                                                                                             | QA-02 konsistensi; QA-03 kinerja saat puncak           |
| UC-05  | Lihat dan unduh transkrip                     | Mahasiswa melihat transkrip (SKS, IPK) dan mengunduh PDF. \[Fakta – tangkapan layar; unduh PDF kadang gagal menurut R-M\]                                                      | QA-02 dan QA-03: sumber data sama dengan KHS           |
| UC-06  | Ajukan sanggahan nilai                        | Mahasiswa mengajukan sanggahan beserta bukti. \[Usulan; saat ini lewat WhatsApp dan formulir prodi menurut R-M\]                                                               | Status Dalam Sanggahan; notifikasi                     |
| UC-07  | Proses sanggahan dan revisi nilai             | Dosen meninjau; perubahan memerlukan persetujuan Kaprodi; nilai direvisi (Dalam Sanggahan → Direvisi → Disahkan). \[Usulan; saat ini berita acara 3–7 hari kerja menurut R-S\] | QA-01: 0 perubahan tanpa persetujuan; alur persetujuan |
| UC-08  | Pantau status sanggahan dan terima notifikasi | Mahasiswa dan dosen melihat status dan menerima notifikasi melalui layanan notifikasi eksternal. \[Usulan; kebutuhan dari R-M dan R-D\]                                        | Event Bus; antarmuka eksternal                         |
| UC-09  | Telusuri log audit nilai                      | Biro Administrasi Akademik dan Kaprodi menelusuri riwayat perubahan nilai. \[Usulan; saat ini riwayat sebagian manual menurut R-S\]                                            | QA-01: log append-only                                 |

## 2.2 Skenario atribut kualitas dan utility tree

**ID skenario: QA-01 \| Atribut: Security – integrity dan accountability (ISO/IEC 25010:2011) \| Sumber target/asumsi: Target dari UTS; kebutuhan dari wawancara (R-S, R-M)**

| **Aspek**      | **Isian**                                                                                                                                      |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Sumber         | Dosen, Kaprodi, atau operator yang mengubah nilai                                                                                              |
| Stimulus       | Perubahan atau revisi nilai setelah nilai berstatus Disahkan                                                                                   |
| Artefak        | Modul Pengesahan Nilai dan Log Audit Nilai                                                                                                     |
| Lingkungan     | Operasi normal, semester berjalan                                                                                                              |
| Respons        | Perubahan hanya diproses lewat persetujuan; setiap perubahan tercatat (siapa, kapan, nilai lama/baru, alasan) pada log yang tidak dapat diubah |
| Ukuran respons | 100% perubahan tercatat; 0 perubahan tanpa persetujuan                                                                                         |

Pengukuran: pada prototipe, jalankan N transisi status dan perubahan nilai, lalu bandingkan jumlah perubahan dengan jumlah catatan audit; coba ubah nilai terkunci tanpa persetujuan. Hasil adalah hasil prototipe, bukan hasil SIAKAD.

**ID skenario: QA-02 \| Atribut: Functional suitability – correctness (konsistensi data) (ISO/IEC 25010:2011) \| Sumber target/asumsi: Target dari UTS; kebutuhan dari wawancara (R-M, R-S)**

| **Aspek**      | **Isian**                                                                                                                  |
|----------------|----------------------------------------------------------------------------------------------------------------------------|
| Sumber         | Dosen atau Kaprodi yang menyimpan atau mengesahkan nilai                                                                   |
| Stimulus       | Nilai disahkan atau direvisi, lalu mahasiswa membuka KHS dan transkrip                                                     |
| Artefak        | Modul KHS, Modul Transkrip, Event Bus Internal, Cache KHS-Transkrip                                                        |
| Lingkungan     | Operasi normal                                                                                                             |
| Respons        | KHS dan transkrip menampilkan nilai yang sama karena sumber data tunggal dan cache diinvalidasi oleh event NilaiDiperbarui |
| Ukuran respons | Selisih sinkronisasi ≤60 detik; keberhasilan sinkronisasi ≥99%                                                             |

Pengukuran: pada prototipe, catat selisih waktu antara pengesahan dan tampilnya nilai baru di KHS dan transkrip untuk N pengesahan. Kondisi awal (as-is): selisih sekitar dua minggu pada satu kasus yang dilaporkan R-M (belum diukur).

**ID skenario: QA-03 \| Atribut: Performance efficiency – time behaviour dan capacity (ISO/IEC 25010:2011) \| Sumber target/asumsi: Target dari UTS; gejala dari wawancara (R-M: 504, logout)**

| **Aspek**      | **Isian**                                                                                          |
|----------------|----------------------------------------------------------------------------------------------------|
| Sumber         | Mahasiswa                                                                                          |
| Stimulus       | Mengakses KHS dan transkrip bersamaan pada hari pengumuman nilai atau masa KRS                     |
| Artefak        | Modul KHS, Modul Transkrip, Cache KHS-Transkrip, Database Akademik                                 |
| Lingkungan     | Beban puncak (±2.000 permintaan bersamaan, asumsi UTS)                                             |
| Respons        | Permintaan dilayani dari cache bila tersedia; sistem tidak mengembalikan galat pada beban tersebut |
| Ukuran respons | p95 ≤2 detik; galat ≤1%; cache hit ≥90%                                                            |

Pengukuran: uji beban pada prototipe dengan data simulasi. Angka 2.000 adalah asumsi kelompok (jumlah pengguna puncak SIAKAD \[DATA BELUM TERSEDIA\]).

**ID skenario: QA-04 \| Atribut: Maintainability – modifiability (ISO/IEC 25010:2011) \| Sumber target/asumsi: Target dari UTS (asumsi kelompok)**

| **Aspek**      | **Isian**                                                                             |
|----------------|---------------------------------------------------------------------------------------|
| Sumber         | Pengembang SIAKAD                                                                     |
| Stimulus       | Perubahan aturan penilaian, misalnya bobot komponen nilai atau format KHS             |
| Artefak        | Modul penilaian pada kode sumber                                                      |
| Lingkungan     | Pengembangan, bukan produksi                                                          |
| Respons        | Perubahan dilakukan pada satu modul tanpa mengubah modul lain; uji regresi dijalankan |
| Ukuran respons | Waktu ≤4 jam; 0 modul lain terdampak; 100% uji regresi lulus                          |

Pengukuran: simulasikan perubahan aturan pada prototipe; hitung jumlah modul yang berubah, waktu, dan hasil uji regresi.

### Utility tree

| <img src="media/image3.png" style="width:6.12366in;height:2.75591in" /> |
|-------------------------------------------------------------------------|

*Gambar 2.1 Utility tree layanan nilai (usulan) • QA-01..QA-04 • Daun berwarna kuning (QA-01 dan QA-03) adalah ASR utama (H,H).*

## 2.3 Utility tree (prioritas)

| **Atribut**            | **Penyempurnaan**                            | **ID QA** | **Penting / sulit** | **Alasan**                                                                                                                                                                    |
|------------------------|----------------------------------------------|-----------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Security               | Integritas dan akuntabilitas perubahan nilai | QA-01     | H / H               | Penting: nilai adalah data inti dan perubahannya manual dan tanpa riwayat otomatis (R-S). Sulit: perlu state machine dan log append-only lintas modul serta alur persetujuan. |
| Functional suitability | Konsistensi KHS dan transkrip                | QA-02     | H / M               | Penting: inkonsistensi ±2 minggu dilaporkan (R-M). Sedang: dapat diatasi dengan sumber data tunggal dan invalidasi cache.                                                     |
| Performance efficiency | Waktu respons saat beban puncak              | QA-03     | H / H               | Penting: 504 dan logout saat pengumuman dan KRS (R-M, R-S). Sulit: berjalan pada platform Gamelan ERP yang terbatas (CON-01); kapasitas riil belum diketahui.                 |
| Maintainability        | Perubahan aturan penilaian                   | QA-04     | M / M               | Menengah: bukan keluhan langsung pengguna; penting bagi pengembang dalam jangka panjang.                                                                                      |

Skala H/M/L adalah usulan penilaian kelompok \[menunggu persetujuan\]. Menurut aturan template, hanya skenario (H, H) menjadi ASR utama: QA-01 dan QA-03. Perlu dicatat: pada UTS, QA-01 dinilai Tinggi/Sedang; penilaian ulang menjadi H/H didasarkan pada bukti wawancara baru.

## 2.4 Kendala (Constraints)

| **ID** | **Kendala**                                                                                                                                                         | **Sumber**                                            | **Dampak desain**                                                                                                  |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| CON-01 | Platform SIAKAD adalah Gamelan ERP (© 2014 Boegis Media); arsitektur usulan harus dapat berjalan di atau berdampingan dengan platform tersebut.                     | Tangkapan layar halaman login \[Fakta\]               | Dipilih modular monolith berlapis, bukan layanan mikro (ADR-001); integrasi login lewat layanan login Gamelan ERP. |
| CON-02 | Data nilai bersifat pribadi; mahasiswa hanya boleh melihat nilainya sendiri (NPM terikat ke akun login).                                                            | Pernyataan anggota kelompok \[Fakta, observasi akun\] | Otorisasi sisi server (RBAC); tidak ada akses lintas akun.                                                         |
| CON-03 | Tim tidak memiliki akses ke kode sumber, basis data, maupun server produksi SIAKAD; rancangan bersifat usulan dan pengujian memakai prototipe dengan data simulasi. | Batasan pelaksanaan proyek                            | Hasil uji dilaporkan sebagai hasil prototipe, bukan hasil SIAKAD.                                                  |
| CON-04 | Prosedur persetujuan perubahan nilai (berita acara, Kaprodi, Wakil Dekan bidang akademik) merupakan kebijakan institusi yang harus tetap dipenuhi.                  | Wawancara (R-S)                                       | Alur persetujuan perlu dimodelkan; perubahan nilai tidak boleh melewati persetujuan.                               |
| CON-05 | Waktu proyek sampai 28 Desember 2026, dengan 5 anggota.                                                                                                             | Jadwal tugas                                          | Lingkup dibatasi pada layanan nilai; prototipe kecil.                                                              |

## 2.5 Concern arsitektural

| **ID** | **Concern**                                              | **Jenis**           | **Catatan**                                                                   |
|--------|----------------------------------------------------------|---------------------|-------------------------------------------------------------------------------|
| CRN-01 | Kepercayaan terhadap kebenaran dan jejak perubahan nilai | Kualitas / audit    | Berkaitan dengan QA-01 dan QA-02.                                             |
| CRN-02 | Transparansi status sanggahan bagi mahasiswa dan dosen   | Pengalaman pengguna | Kebutuhan mahasiswa dan dosen (R-M, R-D); notifikasi lewat layanan eksternal. |
| CRN-03 | Keamanan dan pembatasan hak akses per peran              | Keamanan            | Otorisasi sisi server (RBAC); status ADR-004 menunggu persetujuan kelompok.   |
| CRN-04 | Pemantauan dan penanganan beban puncak                   | Operasional         | Kebutuhan staf akademik: server lebih kuat saat puncak (R-S).                 |
| CRN-05 | Integrasi dengan login dan modul lain Gamelan ERP        | Integrasi           | Detail teknis integrasi \[DATA BELUM TERSEDIA\].                              |

## 2.6 Daftar driver terpilih

| **ID**        | **Jenis**  | **Ringkasan**                                                   | **Prioritas**                | **Status**             |
|---------------|------------|-----------------------------------------------------------------|------------------------------|------------------------|
| UC-01…UC-09   | Fungsional | Input, pengesahan, KHS, transkrip, sanggahan, audit (Tabel 2.1) | Tinggi (UC-03, UC-04, UC-07) | Dirujuk di iterasi 1–3 |
| QA-01         | Kualitas   | Integritas dan audit perubahan nilai                            | Utama (H,H)                  | Rencana iterasi 2      |
| QA-03         | Kualitas   | Kinerja pada beban puncak                                       | Utama (H,H)                  | Rencana iterasi 3      |
| QA-02         | Kualitas   | Konsistensi KHS–transkrip                                       | Tinggi (H,M)                 | Rencana iterasi 3      |
| QA-04         | Kualitas   | Modifiability aturan penilaian                                  | Menengah (M,M)               | Rencana iterasi 4      |
| CON-01        | Kendala    | Platform Gamelan ERP                                            | Tinggi                       | Iterasi 1              |
| CON-02…CON-05 | Kendala    | Privasi, akses terbatas, prosedur persetujuan, jadwal           | Sedang–Tinggi                | Dirujuk                |
| CRN-01…CRN-05 | Concern    | Audit, transparansi, keamanan, puncak, integrasi                | Sedang–Tinggi                | Dirujuk                |
