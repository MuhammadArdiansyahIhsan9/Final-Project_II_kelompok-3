Lampiran A. ADR lengkap 31

Lampiran B. Bukti studi kasus 32

**Lampiran C. Matriks pekerjaan kelompok 33**

## DAFTAR GAMBAR DAN TABEL

Gambar 1.1 Peta power/interest 6

Gambar 2.1 Utility tree layanan nilai  9

Gambar 3.1 Sketsa iterasi 1: struktur tiga lapis dalam satu unit deploy 13

Gambar 3.2 Sketsa iterasi 2: state machine, log audit, otorisasi 15

Gambar 3.3 Sketsa iterasi 3: Event Bus dan cache 17

Gambar 3.4 Sketsa iterasi 4: sanggahan, notifikasi, aturan terisolasi 18

Gambar 4.1 Diagram konteks 20

Gambar 4.2 Arsitektur perangkat lunak (blueprint) 20

Gambar 4.3 Use case diagram 21

Gambar 4.4 Class diagram domain 22

Gambar 4.5 Component diagram 22

Gambar 4.6 Package diagram 23

Gambar 4.7 Sequence diagram pengesahan nilai 23

Gambar 4.7b Sequence diagram sanggahan dan notifikasi 23

Gambar 4.8 Activity diagram proses sanggahan dan revisi 24

Gambar 4.9 State machine status nilai 24

Gambar 4.10 Deployment diagram 24

Gambar 4.11 Gaya arsitektur terpilih 25

Gambar 4.12 Pola arsitektur modular monolith 25

Gambar 4.13 Class diagram pola State 26

Gambar 4.14 Class diagram pola Observer 26

Gambar 4.15 Class diagram pola Cache-Aside 26

Tabel: lihat subbab 1.2, 1.3, 2.1, 2.2, 2.3–2.6, 3.1–3.5, 4.2.5, 4.3, 4.4, 5.1–5.3, Lampiran C (tabel bernomor sesuai subbab)

Repository: \[DATA BELUM TERSEDIA — tautan GitHub untuk penguji\]

BAB I

# Pendahuluan

## 1.1 Latar belakang dan masalah utama

SIAKAD Universitas Muslim Indonesia (UMI) dapat diakses di siakad.umi.ac.id. Halaman login berlabel "Gamelan ERP Academic Support System", dan menu Nilai Matakuliah menyediakan Nilai Lengkap, Nilai KHS, Nilai Akhir, dan Nilai Transkrip \[Fakta – tangkapan layar sisi mahasiswa, Lampiran B\]. Laporan ini dibatasi pada subsistem Academic Management, khususnya layanan nilai: input nilai oleh dosen, pengesahan, KHS, transkrip, dan sanggahan nilai.

Masalah yang ditemukan dari wawancara singkat dengan pengguna (pernyataan responden, belum diukur secara kuantitatif; kode R-M = mahasiswa, R-S = staf akademik, R-D = dosen):

\(1\) Inkonsistensi KHS dan transkrip. KHS sudah menampilkan nilai A, sedangkan transkrip masih B+ (Basis Data, semester 4) selama sekitar dua minggu sampai dilaporkan ke bagian akademik (R-M).

\(2\) Nilai kosong saat KRS dibuka, sehingga batas SKS yang dapat diambil ikut terpengaruh (R-M).

\(3\) Sanggahan nilai dilakukan lewat WhatsApp ke dosen, lalu formulir di prodi beserta bukti. Menurut responden tidak ada status di sistem, sehingga mahasiswa bertanya berulang ke admin prodi (R-M).

\(4\) Perubahan nilai memakai berita acara yang diisi dosen (alasan dan bukti), ditandatangani Kaprodi, disetujui Wakil Dekan bidang akademik, lalu operator membuka kunci dan mengubah nilai; prosesnya 3–7 hari kerja dan riwayat perubahan sebagian besar dicatat manual (R-S).

\(5\) Akses KHS lambat pada hari pengumuman nilai dan masa KRS, dengan galat seperti 504 dan logout otomatis; unduh transkrip PDF kadang gagal (R-M).

Dampaknya: mahasiswa tidak dapat memastikan nilai mana yang sah, perubahan nilai sulit ditelusuri, dan penyelesaian sanggahan lambat dan tidak transparan. Batasan bukti: jumlah, tanggal, dan metode pengambilan wawancara \[DATA BELUM TERSEDIA\]; angka waktu (dua minggu, 3–7 hari kerja) adalah pernyataan responden, bukan hasil pengukuran. Kondisi sisi dosen dan proses pengesahan di sistem belum memiliki bukti langsung berupa tangkapan layar \[DATA BELUM TERSEDIA\].

Masalah utama arsitektural: bagaimana merancang arsitektur layanan nilai yang menjamin integritas dan jejak audit perubahan nilai, konsistensi KHS–transkrip, kinerja pada beban puncak, dan kemudahan perubahan. Rancangan dalam laporan ini adalah (to-be) kelompok dan bukan implementasi SIAKAD saat ini.

## 1.2 Tujuan desain dan jenis proyek (Design Purpose)

| **Aspek**                 | **Isian**                                                                                                                                                                                                                                                                                                         |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tujuan desain**         | Menghasilkan Deskripsi Arsitektur Perangkat Lunak untuk layanan nilai SIAKAD UMI dengan metode ADD 3.0, yang memenuhi skenario kualitas QA-01 sampai QA-04 dan dapat ditelusuri ke driver (use case, kualitas, kendala, concern).                                                                          |
| **Jenis proyek**          | Brownfield: perancangan ulang atas layanan yang sudah berjalan di platform Gamelan ERP. Tim tidak mengakses kode sumber maupun server produksi SIAKAD.                                                                                                                                                   |
| **Kedalaman desain**      | Tingkat arsitektur (struktur modul, komponen, antarmuka, deployment konseptual), dengan prototipe kecil untuk memverifikasi keputusan utama. Bukan desain rinci atau implementasi penuh.                                                                                                                          |
| **Kriteria keberhasilan** | \(a\) 3–4 iterasi ADD terdokumentasi dengan ≥2 alternatif per driver; (b) ≥3 design pattern dengan class diagram; (c) 4+1 view UML 2.5.1 konsisten; (d) hasil prototipe dilaporkan apa adanya terhadap target audit 100%, sinkronisasi ≤60 detik, p95 ≤2 detik, cache hit ≥90%; (e) matriks keterlacakan lengkap. |

## 1.3 Ruang lingkup dan stakeholder

Termasuk: input nilai oleh dosen, pengajuan dan pengesahan nilai, KHS, transkrip, sanggahan dan revisi nilai, log audit nilai, serta notifikasi perubahan status. Tidak termasuk: KRS, pembayaran, absensi, perpustakaan, dan modul SIAKAD lain, kecuali sebagai pihak yang berinteraksi. Layanan notifikasi diperlakukan sebagai komponen eksternal (bukan stakeholder). Dalam proses saat ini, Wakil Dekan bidang akademik dan operator akademik muncul sebagai aktor pendukung.

| **Stakeholder**            | **Peran**                                       | **Power** | **Interest** | **Concern utama**                                                                  |
|----------------------------|-------------------------------------------------|-----------|--------------|------------------------------------------------------------------------------------|
| Mahasiswa                  | Pengguna KHS, transkrip; pengaju sanggahan      | Rendah    | Tinggi       | Nilai benar dan konsisten; status sanggahan dapat dilacak; akses cepat saat puncak |
| Dosen pengampu             | Penginput dan pengaju nilai; pemroses sanggahan | Sedang    | Tinggi       | Input dan koreksi nilai secara daring; perubahan tercatat                          |
| Kepala Program Studi       | Pengesah nilai dan persetujuan perubahan        | Tinggi    | Sedang       | Pengesahan sah dan dapat diaudit; kendali atas perubahan nilai                     |
| Biro Administrasi Akademik | Pengelola data akademik dan operator sistem     | Tinggi    | Tinggi       | Satu sumber data KHS/transkrip; riwayat otomatis; server tahan beban puncak        |

Penilaian power/interest merupakan penilaian kelompok (asumsi), konsisten dengan peta pada Tugas Kelompok I untuk 4 stakeholder yang dipakai di laporan ini: Biro Administrasi Akademik = Manage Closely; Kepala Program Studi = Keep Satisfied; Mahasiswa dan Dosen = Keep Informed. Peta ditunjukkan pada Gambar 1.1. Pernyataan kebutuhan responden: mahasiswa menginginkan status sanggahan yang dapat dilacak dan notifikasi; dosen menginginkan permohonan koreksi daring; staf akademik menginginkan KHS/transkrip dari satu sumber, riwayat otomatis, dan server lebih kuat saat puncak.

<img src="media/image2.png" style="width:3.81587in;height:2.83464in" />

*Gambar 1.1 Peta power/interest • stakeholder (Bab 1.3) • Penilaian kelompok, bukan hasil survei.*

BAB II / LANGKAH 1 ADD

# Driver arsitektur

## 2.1 Kebutuhan fungsional utama (Primary Functionality)

| **ID** | **Use case**                                  | **Deskripsi**                                                                                                                                                                  | **Alasan arsitektural**                                |
|--------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| UC-01  | Input nilai                                   | Dosen mengisi komponen nilai mata kuliah (status Draft).; proses saat ini: sebagian teramati di sisi mahasiswa\]                                                      | Memulai state machine status nilai; dasar QA-01        |
| UC-02  | Ajukan nilai                                  | Dosen mengajukan nilai (Draft → Diajukan). \[\]                                                                                                                          | Transisi status dan hak akses (RBAC)                   |
| UC-03  | Sahkan nilai                                  | Kaprodi mengesahkan nilai (Diajukan → Disahkan, terkunci) dan memicu pencatatan audit.; saat ini disahkan lewat prosedur berita acara\]                               | QA-01 integritas; memicu event NilaiDiperbarui         |
| UC-04  | Lihat KHS                                     | Mahasiswa melihat KHS per tahun akademik dan semester. \[Fakta – tangkapan layar\]                                                                                             | QA-02 konsistensi; QA-03 kinerja saat puncak           |
| UC-05  | Lihat dan unduh transkrip                     | Mahasiswa melihat transkrip (SKS, IPK) dan mengunduh PDF. \[Fakta – tangkapan layar; unduh PDF kadang gagal menurut R-M\]                                                      | QA-02 dan QA-03: sumber data sama dengan KHS           |
| UC-06  | Ajukan sanggahan nilai                        | Mahasiswa mengajukan sanggahan beserta bukti. \[; saat ini lewat WhatsApp dan formulir prodi menurut R-M\]                                                               | Status Dalam Sanggahan; notifikasi                     |
| UC-07  | Proses sanggahan dan revisi nilai             | Dosen meninjau; perubahan memerlukan persetujuan Kaprodi; nilai direvisi (Dalam Sanggahan → Direvisi → Disahkan). \[; saat ini berita acara 3–7 hari kerja menurut R-S\] | QA-01: 0 perubahan tanpa persetujuan; alur persetujuan |
| UC-08  | Pantau status sanggahan dan terima notifikasi | Mahasiswa dan dosen melihat status dan menerima notifikasi melalui layanan notifikasi eksternal. \[; kebutuhan dari R-M dan R-D\]                                        | Event Bus; antarmuka eksternal                         |
| UC-09  | Telusuri log audit nilai                      | Biro Administrasi Akademik dan Kaprodi menelusuri riwayat perubahan nilai. \[; saat ini riwayat sebagian manual menurut R-S\]                                            | QA-01: log append-only                                 |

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

*Gambar 2.1 Utility tree layanan nilai () • QA-01..QA-04 • Daun berwarna kuning (QA-01 dan QA-03) adalah ASR utama (H,H).*

## 2.3 Utility tree (prioritas)

| **Atribut**            | **Penyempurnaan**                            | **ID QA** | **Penting / sulit** | **Alasan**                                                                                                                                                                    |
|------------------------|----------------------------------------------|-----------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Security               | Integritas dan akuntabilitas perubahan nilai | QA-01     | H / H               | Penting: nilai adalah data inti dan perubahannya manual dan tanpa riwayat otomatis (R-S). Sulit: perlu state machine dan log append-only lintas modul serta alur persetujuan. |
| Functional suitability | Konsistensi KHS dan transkrip                | QA-02     | H / M               | Penting: inkonsistensi ±2 minggu dilaporkan (R-M). Sedang: dapat diatasi dengan sumber data tunggal dan invalidasi cache.                                                     |
| Performance efficiency | Waktu respons saat beban puncak              | QA-03     | H / H               | Penting: 504 dan logout saat pengumuman dan KRS (R-M, R-S). Sulit: berjalan pada platform Gamelan ERP yang terbatas (CON-01); kapasitas riil belum diketahui.                 |
| Maintainability        | Perubahan aturan penilaian                   | QA-04     | M / M               | Menengah: bukan keluhan langsung pengguna; penting bagi pengembang dalam jangka panjang.                                                                                      |

Skala H/M/L adalah  penilaian kelompok \[menunggu persetujuan\]. Menurut aturan template, hanya skenario (H, H) menjadi ASR utama: QA-01 dan QA-03. Perlu dicatat: pada UTS, QA-01 dinilai Tinggi/Sedang; penilaian ulang menjadi H/H didasarkan pada bukti wawancara baru.

## 2.4 Kendala (Constraints)

| **ID** | **Kendala**                                                                                                                                                         | **Sumber**                                            | **Dampak desain**                                                                                                  |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| CON-01 | Platform SIAKAD adalah Gamelan ERP (© 2014 Boegis Media); arsitektur  harus dapat berjalan di atau berdampingan dengan platform tersebut.                     | Tangkapan layar halaman login \[Fakta\]               | Dipilih modular monolith berlapis, bukan layanan mikro (ADR-001); integrasi login lewat layanan login Gamelan ERP. |
| CON-02 | Data nilai bersifat pribadi; mahasiswa hanya boleh melihat nilainya sendiri (NPM terikat ke akun login).                                                            | Pernyataan anggota kelompok \[Fakta, observasi akun\] | Otorisasi sisi server (RBAC); tidak ada akses lintas akun.                                                         |
| CON-03 | Tim tidak memiliki akses ke kode sumber, basis data, maupun server produksi SIAKAD; rancangan bersifat  dan pengujian memakai prototipe dengan data simulasi. | Batasan pelaksanaan proyek                            | Hasil uji dilaporkan sebagai hasil prototipe, bukan hasil SIAKAD.                                                  |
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

BAB III / LANGKAH 2–7 ADD

# Peta dan catatan iterasi

## 3.1 Peta iterasi

| **Iterasi** | **Tujuan**                                | **Driver**                                        | **Elemen**                                                   | **Materi / keluaran**                    |
|-------------|-------------------------------------------|---------------------------------------------------|--------------------------------------------------------------|------------------------------------------|
| 1           | Struktur utama sistem                     | CON-01, QA-04, UC-01..09                          | Sistem layanan nilai; lapisan; platform Gamelan ERP          | Gambar 3.1; ADR-001                      |
| 2           | Integritas dan audit nilai                | QA-01, UC-02, UC-03, UC-07, UC-09, CRN-01, CRN-03 | Modul Pengesahan Nilai; Log Audit Nilai; Otorisasi           | Gambar 3.2; ADR-003, ADR-004 (diusulkan) |
| 3           | Konsistensi dan kinerja KHS–transkrip     | QA-02, QA-03, UC-04, UC-05, CRN-04                | Event Bus Internal; Cache KHS-Transkrip; Modul KHS/Transkrip | Gambar 3.3; ADR-002                      |
| 4           | Sanggahan, notifikasi, dan isolasi aturan | QA-04, UC-06, UC-08, CRN-02, CRN-05               | Modul Sanggahan; Adapter Notifikasi; Aturan Penilaian        | Gambar 3.4; hasil prototipe U4           |

## 3.2 Catatan iterasi 1

Tanggal: 27 Desember 2026 \| Rujukan hasil iterasi sebelumnya: Driver Bab II; UTS ADR-001 (modular monolith berlapis)

### Langkah 2. Tujuan iterasi dan driver terpilih

| **Aspek**                      | **Isian**                                                                                                                                                                        |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tujuan iterasi                 | Menetapkan struktur utama (dekomposisi tingkat atas) sistem layanan nilai yang sesuai dengan platform Gamelan ERP dan mudah diubah.                                              |
| ID driver dan alasan pemilihan | CON-01 (platform Gamelan ERP) dan QA-04 (modifiability) dipilih lebih dulu karena memengaruhi semua keputusan struktur berikutnya; seluruh UC-01..09 menjadi cakupan fungsional. |

### Langkah 3. Elemen yang disempurnakan

| **Elemen**                               | **Kondisi awal / alasan dipilih**                                                                                               |
|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Sistem layanan nilai SIAKAD (seluruhnya) | Ada di dalam SIAKAD pada platform Gamelan ERP; struktur internalnya \[DATA BELUM TERSEDIA\]. Dipecah menjadi lapisan dan modul. |
| Platform Gamelan ERP                     | Dipertahankan sebagai batas eksternal (login, modul lain). Tidak diubah oleh rancangan ini.                                     |

### Langkah 4. Konsep desain dan alternatif

| **Driver**    | **Alternatif**                                          | **Kelebihan**                                                                                | **Kekurangan**                                                                  | **Pilihan** |
|---------------|---------------------------------------------------------|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-------------|
| CON-01, QA-04 | A. Modular monolith berlapis                            | Cocok dengan platform tunggal; batas modul jelas; satu unit deploy; skor tertimbang UTS 4,25 | Skala per modul tidak independen                                                | Dipilih     |
| CON-01, QA-04 | B. Microservices tiga layanan                           | Skala dan deploy independen                                                                  | Operasional kompleks; konsistensi data antarlayanan; tim 5 orang; skor UTS 3,30 | Ditolak     |
| QA-04         | C. Menambah kode langsung ke platform tanpa batas modul | Paling cepat dibuat                                                                          | Perubahan sulit diisolasi; dampak lintas fitur                                  | Ditolak     |

Rasional: A paling selaras dengan CON-01 dan sumber daya tim (skor UTS A = 4,25 vs B = 3,30; kriteria dan bobot ada pada UTS). Asumsi: kode platform dapat dikelompokkan per modul \[asumsi, tidak dapat diverifikasi karena tidak ada akses kode\]. Dampak: skala horizontal per modul dibatasi; ditangani cache pada iterasi 3.

### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| **Elemen**              | **Tanggung jawab**                               | **Antarmuka / kontrak**                                 |
|-------------------------|--------------------------------------------------|---------------------------------------------------------|
| Lapisan Presentasi      | Menampilkan antarmuka dosen, mahasiswa, pengesah | Memanggil lapisan Logika; tidak mengakses data langsung |
| Lapisan Logika Aplikasi | Aturan dan alur layanan nilai                    | Antarmuka modul; menerbitkan event                      |
| Lapisan Data            | Menyimpan nilai dan log                          | Antarmuka akses data (repositori)                       |

### Langkah 6. Sketsa view dan keputusan desain

### Sketsa hasil iterasi

| <img src="media/image4.png" style="width:5.51181in;height:1.39659in" /> |
|-------------------------------------------------------------------------|

*Gambar 3.1 Sketsa iterasi 1: struktur tiga lapis dalam satu unit deploy • CON-01, QA-04 • Diturunkan dari ADR-001.*

| **Keputusan / lokasi**                                                             | **Driver**    | **Rasional / asumsi**                            | **ID ADR** |
|------------------------------------------------------------------------------------|---------------|--------------------------------------------------|------------|
| Modular monolith tiga lapis; dependensi hanya ke bawah                             | CON-01, QA-04 | Asumsi: platform mengizinkan pengelompokan modul | ADR-001    |
| Batas modul per fitur layanan nilai (input, pengesahan, sanggahan, KHS, transkrip) | QA-04         | Meminimalkan dampak perubahan                    | ADR-001    |

### Langkah 7. Analisis dan tinjauan

| **Driver** | **Status**         | **Bukti / alasan**                           | **Risiko / tindak lanjut**                              |
|------------|--------------------|----------------------------------------------|---------------------------------------------------------|
| CON-01     | Terpenuhi (desain) | Struktur tidak mengubah platform; Gambar 3.1 | Integrasi detail dengan Gamelan \[DATA BELUM TERSEDIA\] |
| QA-04      | Sebagian           | Batas modul tersedia; diuji pada iterasi 4   | Perlu verifikasi pada prototipe                         |

Kesimpulan: struktur dasar ditetapkan. Iterasi berikutnya memperhalus Modul Pengesahan Nilai (QA-01).

## 3.3 Catatan iterasi 2

Tanggal: 27 Desember 2026 \| Rujukan hasil iterasi sebelumnya: Iterasi 1; UTS ADR-003 (state machine dan Log Audit)

### Langkah 2. Tujuan iterasi dan driver terpilih

| **Aspek**                      | **Isian**                                                                                                                                                          |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tujuan iterasi                 | Menjamin integritas dan jejak audit setiap perubahan nilai.                                                                                                        |
| ID driver dan alasan pemilihan | QA-01 (H,H; ASR utama), UC-02, UC-03, UC-07, UC-09, CRN-01, CRN-03. Dipilih setelah struktur karena ASR utama menuntut keputusan struktural pada modul pengesahan. |

### Langkah 3. Elemen yang disempurnakan

| **Elemen**                              | **Kondisi awal / alasan dipilih**                                                                                                  |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| Modul Pengesahan Nilai (lapisan Logika) | Belum ada pemilik tunggal status nilai; saat ini perubahan lewat berita acara dan operator (R-S). Dijadikan pemilik state machine. |
| Log Audit Nilai (lapisan Data)          | Riwayat sebagian manual (R-S). Dibuat komponen terpisah, append-only.                                                              |
| Otorisasi (RBAC)                        | Pembatasan peran; dibuat komponen lintas modul.                                                                                    |

### Langkah 4. Konsep desain dan alternatif

| **Driver** | **Alternatif**                                                  | **Kelebihan**                                                                    | **Kekurangan**                                                  | **Pilihan** |
|------------|-----------------------------------------------------------------|----------------------------------------------------------------------------------|-----------------------------------------------------------------|-------------|
| QA-01      | A. Kolom status + trigger basis data                            | Sederhana                                                                        | Aturan transisi tersebar di basis data; sulit diuji dan diaudit | Ditolak     |
| QA-01      | B. State machine di modul + Log Audit append-only berantai hash | Transisi eksplisit; semua perubahan lewat satu jalur; mudah diuji (prototipe U1) | Perlu disiplin: semua penulisan lewat modul                     | Dipilih     |
| QA-01      | C. Event sourcing penuh                                         | Riwayat lengkap dan dapat diputar ulang                                          | Kompleks untuk tim dan platform lama                            | Ditolak     |

Rasional: B menjadikan Modul Pengesahan Nilai satu-satunya jalur tulis, sehingga 100% perubahan dapat dicatat. Konsekuensi: modul lain tidak boleh menulis nilai langsung. Asumsi: basis data dapat dibatasi hak tulisnya \[asumsi\]. Dampak pada QA-03: tulis audit menambah biaya kecil per pengesahan.

### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| **Elemen**             | **Tanggung jawab**                                                           | **Antarmuka / kontrak**                             |
|------------------------|------------------------------------------------------------------------------|-----------------------------------------------------|
| Modul Pengesahan Nilai | Memegang state machine; memeriksa hak; menulis nilai; memicu audit dan event | aksi(aktor, peran, npm, mk, aksi); input_nilai(...) |
| Log Audit Nilai        | Menyimpan catatan append-only berantai hash                                  | tambah(catatan); verifikasi()                       |
| Otorisasi (RBAC)       | Memeriksa hak peran terhadap aksi                                            | boleh(peran, aksi)                                  |

### Langkah 6. Sketsa view dan keputusan desain

### Sketsa hasil iterasi

| <img src="media/image5.png" style="width:5.51181in;height:1.66333in" /> |
|-------------------------------------------------------------------------|

*Gambar 3.2 Sketsa iterasi 2: state machine, log audit, otorisasi • QA-01 • Diturunkan dari ADR-003 dan ADR-004 (diusulkan).*

| **Keputusan / lokasi**                                                            | **Driver**     | **Rasional / asumsi**                    | **ID ADR** |
|-----------------------------------------------------------------------------------|----------------|------------------------------------------|------------|
| Status nilai: Draft → Diajukan → Disahkan (terkunci) → Dalam Sanggahan → Direvisi | QA-01          | Transisi dan peran penentu: Gambar 4.9   | ADR-003    |
| Log Audit Nilai append-only dengan rantai hash                                    | QA-01, CRN-01  | Menunjukkan pengubahan catatan           | ADR-003    |
| Otorisasi sisi server berbasis peran (RBAC)                                       | CRN-03, CON-02 | Diusulkan; menunggu persetujuan kelompok | ADR-004    |

### Langkah 7. Analisis dan tinjauan

| **Driver** | **Status**               | **Bukti / alasan**                                                                   | **Risiko / tindak lanjut**                                                                              |
|------------|--------------------------|--------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| QA-01      | Terpenuhi pada prototipe | U1: 2000 operasi, 154 diterima, 154 catatan audit (100%), 0 perubahan terkunci lolos | Kelengkapan audit berlaku jika semua tulis lewat modul; penegakan di basis data \[DATA BELUM TERSEDIA\] |
| CRN-03     | Sebagian                 | Otorisasi diuji pada prototipe (peran salah ditolak)                                 | ADR-004 belum disetujui                                                                                 |

Kesimpulan: QA-01 terpenuhi pada prototipe. Berikutnya QA-02 dan QA-03.

## 3.4 Catatan iterasi 3

Tanggal: 27 Desember 2026 \| Rujukan hasil iterasi sebelumnya: Iterasi 2; UTS ADR-002 (Event Bus Internal)

### Langkah 2. Tujuan iterasi dan driver terpilih

| **Aspek**                      | **Isian**                                                                                                                                |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Tujuan iterasi                 | Menjaga konsistensi KHS dan transkrip serta kinerja pada beban puncak.                                                                   |
| ID driver dan alasan pemilihan | QA-02 (H,M), QA-03 (H,H; ASR utama), UC-04, UC-05, CRN-04. Dipilih setelah QA-01 karena bergantung pada event pengesahan dari iterasi 2. |

### Langkah 3. Elemen yang disempurnakan

| **Elemen**                    | **Kondisi awal / alasan dipilih**                                                                              |
|-------------------------------|----------------------------------------------------------------------------------------------------------------|
| Modul KHS dan Modul Transkrip | Dalam kondisi sekarang KHS dan transkrip dapat berbeda (R-M); dipecah dua modul yang membaca sumber data sama. |
| Event Bus Internal            | Baru; menyalurkan event NilaiDiperbarui.                                                                       |
| Cache KHS-Transkrip           | Baru; cache-aside dengan TTL dan invalidasi.                                                                   |

### Langkah 4. Konsep desain dan alternatif

| **Driver** | **Alternatif**                                           | **Kelebihan**                                            | **Kekurangan**                        | **Pilihan**                         |
|------------|----------------------------------------------------------|----------------------------------------------------------|---------------------------------------|-------------------------------------|
| QA-02      | A. Tulis ke tabel KHS dan transkrip terpisah (duplikasi) | Baca cepat                                               | Risiko selisih; dua penulisan         | Ditolak                             |
| QA-02      | B. Event Bus + invalidasi cache                          | Sumber data tunggal; invalidasi terpicu pengesahan       | Perlu event yang andal                | Dipilih                             |
| QA-02      | C. Cache dengan TTL saja                                 | Paling sederhana                                         | Selisih hingga TTL (U2: 60 detik)     | Ditolak                             |
| QA-03      | A. Menambah kapasitas server saja                        | Tidak mengubah desain                                    | Biaya; kapasitas riil tidak diketahui | Ditolak (sebagai satu-satunya cara) |
| QA-03      | B. Cache-aside pada KHS/transkrip                        | Mengurangi beban basis data (U3: tanpa cache p95 2.11 s) | Cold start tetap lambat               | Dipilih                             |

Rasional: B mengikat konsistensi (QA-02) dan kinerja (QA-03) pada satu mekanisme: event pengesahan menginvalidasi cache. Asumsi: ±2.000 pengguna serentak dan latensi basis data 20 ms adalah asumsi simulasi. Dampak pada QA-01: event diterbitkan setelah audit tercatat.

### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| **Elemen**                  | **Tanggung jawab**                    | **Antarmuka / kontrak**                    |
|-----------------------------|---------------------------------------|--------------------------------------------|
| Event Bus Internal          | Meneruskan event ke pelanggan         | publish(topik, data); subscribe(topik, fn) |
| Cache KHS-Transkrip         | Menyimpan hasil baca per (jenis, npm) | get(k); put(k, v); invalidate(k)           |
| Modul KHS / Modul Transkrip | Menyajikan nilai berstatus Disahkan   | khs(npm); transkrip(npm)                   |

### Langkah 6. Sketsa view dan keputusan desain

### Sketsa hasil iterasi

| <img src="media/image6.png" style="width:5.51181in;height:1.61881in" /> |
|-------------------------------------------------------------------------|

*Gambar 3.3 Sketsa iterasi 3: Event Bus dan cache • QA-02, QA-03 • Diturunkan dari ADR-002.*

| **Keputusan / lokasi**                                 | **Driver**   | **Rasional / asumsi**        | **ID ADR** |
|--------------------------------------------------------|--------------|------------------------------|------------|
| Event NilaiDiperbarui diterbitkan setelah pengesahan   | QA-02        | Pelanggan: invalidator cache | ADR-002    |
| Cache-aside KHS/transkrip, TTL 60 detik dan invalidasi | QA-02, QA-03 | TTL adalah asumsi            | ADR-002    |

### Langkah 7. Analisis dan tinjauan

| **Driver** | **Status**                                        | **Bukti / alasan**                                                | **Risiko / tindak lanjut**                                  |
|------------|---------------------------------------------------|-------------------------------------------------------------------|-------------------------------------------------------------|
| QA-02      | Terpenuhi pada prototipe                          | U2: selisih 0 detik dengan event; 60 detik hanya-TTL (target ≤60) | Dalam proses tunggal; latensi jaringan/replika tidak diukur |
| QA-03      | Belum terpenuhi (cold) / terpenuhi (cache hangat) | U3 cold: p95 2.10 s, hit 60%; cache hangat: p95 0.00 s, hit 100%  | Perlu pemanasan cache; angka simulasi                       |

Kesimpulan: QA-02 terpenuhi pada prototipe; QA-03 hanya terpenuhi bila cache dipanaskan. Ini dicatat sebagai risiko.

## 3.5 Catatan iterasi 4

Tanggal: 27 Desember 2026 \| Rujukan hasil iterasi sebelumnya: Iterasi 3; hasil prototipe U4

### Langkah 2. Tujuan iterasi dan driver terpilih

| **Aspek**                      | **Isian**                                                                                                                |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Tujuan iterasi                 | Menambahkan sanggahan dengan notifikasi dan mengisolasi aturan penilaian.                                                |
| ID driver dan alasan pemilihan | QA-04 (M,M), UC-06, UC-08, CRN-02, CRN-05. Dipilih terakhir karena memakai Event Bus dan state machine dari iterasi 2–3. |

### Langkah 3. Elemen yang disempurnakan

| **Elemen**            | **Kondisi awal / alasan dipilih**                                         |
|-----------------------|---------------------------------------------------------------------------|
| Modul Sanggahan Nilai | Saat ini lewat WhatsApp dan formulir prodi, tanpa status di sistem (R-M). |
| Adapter Notifikasi    | Baru; menjembatani Event Bus ke Notification Service (eksternal).         |
| Aturan Penilaian      | Bobot dan skala dikumpulkan dalam satu modul.                             |

### Langkah 4. Konsep desain dan alternatif

| **Driver**    | **Alternatif**                                    | **Kelebihan**                            | **Kekurangan**                          | **Pilihan** |
|---------------|---------------------------------------------------|------------------------------------------|-----------------------------------------|-------------|
| CRN-02, UC-08 | A. UI memeriksa status berkala (polling)          | Tanpa komponen baru                      | Beban tambahan; notifikasi tidak aktif  | Ditolak     |
| CRN-02, UC-08 | B. Push melalui Adapter Notifikasi dari Event Bus | Memanfaatkan event; status dapat dilacak | Bergantung layanan notifikasi eksternal | Dipilih     |
| QA-04         | A. Aturan tersebar di beberapa modul              | Tanpa refaktor                           | Perubahan menyentuh banyak modul        | Ditolak     |
| QA-04         | B. Modul aturan terisolasi                        | Perubahan satu berkas (U4)               | Perlu antarmuka stabil                  | Dipilih     |

Rasional: sanggahan memakai state machine yang sama (status Dalam Sanggahan) sehingga tercatat di audit. Asumsi: layanan notifikasi eksternal tersedia \[DATA BELUM TERSEDIA: bentuk integrasi sebenarnya\]. Dampak: tidak ada pada QA-01..03.

### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| **Elemen**            | **Tanggung jawab**                      | **Antarmuka / kontrak**                     |
|-----------------------|-----------------------------------------|---------------------------------------------|
| Modul Sanggahan Nilai | Menerima sanggahan; memicu transisi     | ajukan(npm, mk, alasan, bukti); proses(...) |
| Adapter Notifikasi    | Mengirim notifikasi saat status berubah | perbarui(event) → Notification Service      |
| Aturan Penilaian      | Bobot komponen, skala huruf             | nilai_akhir(komponen); huruf_bobot(angka)   |

### Langkah 6. Sketsa view dan keputusan desain

### Sketsa hasil iterasi

| <img src="media/image7.png" style="width:5.51181in;height:1.69594in" /> |
|-------------------------------------------------------------------------|

*Gambar 3.4 Sketsa iterasi 4: sanggahan, notifikasi, aturan terisolasi • QA-04, CRN-02 • Diturunkan dari rancangan iterasi 1–3.*

| **Keputusan / lokasi**                    | **Driver**    | **Rasional / asumsi**        | **ID ADR** |
|-------------------------------------------|---------------|------------------------------|------------|
| Sanggahan memakai state machine yang sama | UC-06, UC-07  | Konsisten dengan QA-01       | ADR-003    |
| Notifikasi via Adapter dan Event Bus      | UC-08, CRN-02 | Bergantung layanan eksternal | ADR-002    |
| Aturan penilaian dalam satu modul         | QA-04         | Diuji U4                     | ADR-001    |

### Langkah 7. Analisis dan tinjauan

| **Driver** | **Status**         | **Bukti / alasan**                                                                           | **Risiko / tindak lanjut**                  |
|------------|--------------------|----------------------------------------------------------------------------------------------|---------------------------------------------|
| QA-04      | Sebagian           | U4: ubah batas nilai A dari 85 ke 80 → 1 berkas berubah, 0 modul lain, uji regresi lulus: ya | Waktu kerja manusia (≤4 jam) tidak diukur   |
| CRN-02     | Terpenuhi (desain) | Status sanggahan tersedia sebagai state dan notifikasi                                       | Belum diuji dengan layanan notifikasi nyata |

Kesimpulan: seluruh driver utama telah ditangani. Risiko tersisa: QA-03 cold start, waktu modifikasi, integrasi Gamelan dan notifikasi.

BAB IV

# Desain arsitektur dan views

## 4.1 Ikhtisar struktur dan views

Arsitektur  adalah modular monolith berlapis (Presentasi, Logika Aplikasi, Data) dengan gaya tambahan Publish–Subscribe melalui Event Bus Internal. Modul Pengesahan Nilai memiliki state machine status nilai dan menjadi satu-satunya jalur tulis; Log Audit Nilai bersifat append-only; Cache KHS-Transkrip melayani Modul KHS dan Modul Transkrip. Seluruh gambar adalah rancangan  kelompok (bukan implementasi SIAKAD) dan diberi nomor yang sama dengan sumber di folder diagram pada repository. Pendekatan view mengikuti 4+1 \[5\] dan UML 2.5.1 \[6\].

### 4.1.1 Diagram konteks

| <img src="media/image8.png" style="width:5.8967in;height:2.3622in" /> |
|-----------------------------------------------------------------------|

*Gambar 4.1 Diagram konteks • CON-01, CRN-05 • Empat stakeholder berinteraksi dengan layanan; login Gamelan ERP dan Notification Service adalah pihak eksternal.*

### 4.1.2 Gambar arsitektur perangkat lunak

| <img src="media/image9.png" style="width:2.60954in;height:3.07087in" /> |
|-------------------------------------------------------------------------|

*Gambar 4.2 Arsitektur perangkat lunak (blueprint) • QA-01..QA-04 • Tiga lapis dengan Event Bus Internal pada lapisan Logika.*

### 4.1.3 Pemetaan views

| **View**    | **Diagram / nomor gambar**                                                        | **Driver / uraian**                                  |
|-------------|-----------------------------------------------------------------------------------|------------------------------------------------------|
| Logical     | Gambar 4.4 (class), Gambar 4.13–4.15 (pola desain)                                | Struktur domain dan pola; QA-01, QA-02, QA-04        |
| Development | Gambar 4.5 (komponen), Gambar 4.6 (paket)                                         | Dekomposisi modul dan paket; QA-04, CON-01           |
| Process     | Gambar 4.7 dan 4.7b (sequence), Gambar 4.8 (activity), Gambar 4.9 (state machine) | Alur pengesahan, sanggahan, dan status; QA-01, QA-02 |
| Physical    | Gambar 4.10 (deployment)                                                          | Node dan alokasi; QA-03, CON-01                      |
| +1 Scenario | Gambar 4.3 (use case) dan QA-01..QA-04                                            | Menghubungkan view dengan UC dan skenario kualitas   |

## 4.2 Representasi diagram

### 4.2.1 Use case diagram

| <img src="media/image10.png" style="width:3.08709in;height:3.30709in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.3 Use case diagram • UC-01..UC-09 • Aktor: Dosen, Kaprodi, Mahasiswa, Biro Administrasi Akademik; Notification Service eksternal.*

### 4.2.2 Class diagram

| <img src="media/image11.png" style="width:4.90832in;height:2.91338in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.4 Class diagram domain • QA-01, QA-02 • Nilai, ModulPengesahan, LogAudit, Sanggahan, KHS, Transkrip, Otorisasi.*

### 4.2.3 Component diagram

| <img src="media/image12.png" style="width:3.50982in;height:3.38583in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.5 Component diagram • QA-01..QA-04 • Komponen mengikuti nama final yang disepakati kelompok.*

### 4.2.4 Package diagram

| <img src="media/image13.png" style="width:3.85986in;height:2.3622in" /> |
|-------------------------------------------------------------------------|

*Gambar 4.6 Package diagram • QA-04 • Dependensi paket mengarah ke bawah.*

### 4.2.5 Sequence diagram

| <img src="media/image14.png" style="width:4.99455in;height:2.44094in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.7 Sequence diagram pengesahan nilai • QA-01, QA-02, UC-03, UC-04 • Pengesahan memicu audit, event, dan invalidasi cache.*

<img src="media/image15.png" style="width:4.24338in;height:2.04724in" />

*Gambar 4.7b Sequence diagram sanggahan dan notifikasi • UC-06, UC-08 • Notification Service eksternal.*

### 4.2.6 Activity diagram

| <img src="media/image16.png" style="width:1.12138in;height:3.14961in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.8 Activity diagram proses sanggahan dan revisi • UC-06, UC-07 •  (to-be); proses saat ini memakai berita acara (R-S).*

### 4.2.7 State machine diagram

| <img src="media/image17.png" style="width:6.29921in;height:0.80538in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.9 State machine status nilai • QA-01 • Transisi dan peran penentu sesuai ADR-003.*

### 4.2.8 Deployment diagram

| <img src="media/image18.png" style="width:4.96914in;height:2.59843in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.10 Deployment diagram • CON-01, QA-03 • Lokasi server aplikasi belum terverifikasi.*

## 4.3 Gaya arsitektur dan pola desain terpilih

| **Tingkat**     | **Pilihan**                  | **Elemen**                                               | **Driver / alasan / konsekuensi**                                               |
|-----------------|------------------------------|----------------------------------------------------------|---------------------------------------------------------------------------------|
| Gaya arsitektur | Layered + Publish–Subscribe  | Tiga lapis; Event Bus Internal                           | QA-04, QA-02, QA-03. Konsekuensi: aliran tidak langsung pada event perlu diuji. |
| Pola arsitektur | Modular monolith             | Modul per fitur dalam satu unit deploy                   | CON-01, QA-04. Alternatif microservices ditolak (ADR-001).                      |
| Pola desain 1   | State                        | Nilai, StateNilai, 5 kelas status                        | QA-01. Prototipe memakai tabel transisi (penyederhanaan dari pola State).       |
| Pola desain 2   | Observer (Publish–Subscribe) | EventBus, Pelanggan, InvalidatorCache, AdapterNotifikasi | QA-02, UC-08. Prototipe: EventBus.subscribe/publish.                            |
| Pola desain 3   | Cache-Aside                  | Penyaji, Cache, RepositoriNilai                          | QA-03. Prototipe: kelas Cache dan Penyaji.                                      |

### Diagram gaya arsitektur terpilih

| <img src="media/image19.png" style="width:4.22795in;height:2.3622in" /> |
|-------------------------------------------------------------------------|

*Gambar 4.11 Gaya arsitektur terpilih • Sumber: Bass dkk. \[2\] • Layered (QA-04, CON-01) dan Publish–Subscribe (QA-02, QA-03).*

### Diagram pola arsitektur terpilih

| <img src="media/image20.png" style="width:2.50695in;height:2.3622in" /> |
|-------------------------------------------------------------------------|

*Gambar 4.12 Pola arsitektur modular monolith • Sumber: ADR-001 • Dependensi ke bawah; Event Bus sebagai jalur tidak langsung.*

### Diagram kelas pola desain 1

| <img src="media/image21.png" style="width:4.95669in;height:2.28346in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.13 Class diagram pola State • QA-01 • Sumber: Gamma dkk. \[7\].*

### Diagram kelas pola desain 2

| <img src="media/image22.png" style="width:3.2611in;height:2.44094in" /> |
|-------------------------------------------------------------------------|

*Gambar 4.14 Class diagram pola Observer • QA-02, UC-08 • Sumber: Gamma dkk. \[7\].*

### Diagram kelas pola desain 3

| <img src="media/image23.png" style="width:2.61126in;height:2.12598in" /> |
|--------------------------------------------------------------------------|

*Gambar 4.15 Class diagram pola Cache-Aside • QA-03 • Pola akses data umum; dipakai pada prototipe.*

## 4.4 Rancangan berbasis komponen dan cloud

| **Komponen**              | **Disediakan**                       | **Dibutuhkan**                                     | **Node / model layanan**                                    |
|---------------------------|--------------------------------------|----------------------------------------------------|-------------------------------------------------------------|
| Modul Pengesahan Nilai    | Status dan aksi nilai                | Otorisasi, Log Audit, Event Bus, Database Akademik | Server aplikasi (Portal SIAKAD)                             |
| Cache KHS-Transkrip       | Hasil baca KHS/transkrip             | Database Akademik                                  | Server aplikasi; memori                                     |
| Event Bus Internal        | Event NilaiDiperbarui, StatusBerubah | Pelanggan: invalidator cache, Adapter Notifikasi   | Server aplikasi (dalam proses)                              |
| Log Audit Nilai           | Catatan audit append-only            | Penyimpanan log                                    | Server basis data                                           |
| Layanan Login Gamelan ERP | Autentikasi (eksternal)              | —                                                  | Platform Gamelan ERP (CON-01)                               |
| Notification Service      | Pengiriman notifikasi (eksternal)    | Adapter Notifikasi                                 | Layanan eksternal \[DATA BELUM TERSEDIA: bentuk integrasi\] |

Catatan: peran Notification Service dan Layanan Login diambil dari UTS dan bukti layar; keduanya belum diverifikasi lebih lanjut.

| **Aspek**               | **Isian**                                                                                                                                                                                     |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Model penerapan cloud   | On-premises/private (server kampus) tetap dipertahankan; tidak ada bukti SIAKAD memakai cloud \[DATA BELUM TERSEDIA\]. Cloud hanya opsi bila kapasitas cache dan replika baca perlu ditambah. |
| Dampak kualitas & biaya | Kinerja: cache mengurangi beban basis data (prototipe U3). Biaya perangkat keras/cloud belum dihitung \[DATA BELUM TERSEDIA\].                                                                |
| Keamanan & operasi      | Otorisasi sisi server, log audit append-only, pemantauan beban puncak (CRN-04). Pencadangan dan pemulihan belum dirancang rinci.                                                              |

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

BAB VI

# Penutup

## 6.1 Kesimpulan dan rekomendasi

Rancangan arsitektur layanan nilai SIAKAD yang diusulkan (modular monolith berlapis dengan state machine, log audit append-only, Event Bus Internal, dan cache) menjawab keempat driver utama pada prototipe: audit 100% tanpa perubahan terkunci yang lolos (QA-01), selisih sinkronisasi 0 detik dengan event dibandingkan 60 detik hanya-TTL (QA-02), perubahan aturan terisolasi pada satu berkas (QA-04). Satu target belum tercapai: QA-03 saat cache dingin (p95 2.10 s, hit 60%) dan baru tercapai saat cache hangat (p95 0.00 s). Semua angka berasal dari prototipe dan data simulasi, bukan SIAKAD UMI.

Rekomendasi: (1) memanaskan cache setelah pengesahan massal dan sebelum masa KRS; (2) mengukur kondisi SIAKAD sebenarnya (jumlah pengguna puncak, latensi basis data) sebelum menetapkan target; (3) merancang penegakan append-only di tingkat basis data; (4) memutuskan ADR-004 (otorisasi sisi server); (5) mengonfirmasi bentuk integrasi dengan Gamelan ERP dan layanan notifikasi.

## Daftar pustaka

\[1\] H. Cervantes and R. Kazman, Designing Software Architectures: A Practical Approach. Boston, MA, USA: Addison-Wesley, 2016.

\[2\] L. Bass, P. Clements, and R. Kazman, Software Architecture in Practice, 4th ed. Boston, MA, USA: Addison-Wesley, 2021.

\[3\] ISO/IEC 25010:2011, Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — System and software quality models, 2011.

\[4\] ISO/IEC/IEEE 42010:2022, Software, systems and enterprise — Architecture description, 2022.

\[5\] P. B. Kruchten, "The 4+1 view model of architecture," IEEE Software, vol. 12, no. 6, pp. 42–50, Nov. 1995.

\[6\] Object Management Group, Unified Modeling Language (UML) Specification, Version 2.5.1, Dec. 2017.

\[7\] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, Design Patterns: Elements of Reusable Object-Oriented Software. Reading, MA, USA: Addison-Wesley, 1994.

\[8\] R. Kazman, M. Klein, and P. Clements, "ATAM: Method for architecture evaluation," Software Engineering Institute, Carnegie Mellon Univ., Pittsburgh, PA, USA, Tech. Rep. CMU/SEI-2000-TR-004, 2000.

\[9\] M. Nygard, "Documenting architecture decisions," Cognitect Blog, Nov. 2011.

\[10\] A. L. Mendelow, "Environmental scanning—the impact of the stakeholder concept," in Proc. 2nd Int. Conf. Information Systems, Cambridge, MA, USA, 1981, pp. 407–418.

## Lampiran A. ADR lengkap

ADR lengkap disimpan pada folder /adr di repository; ringkasan:

**ADR-001: Modular monolith berlapis — Diterima (11 November 2026, UTS)**

Konteks: CON-01 (Gamelan ERP) dan QA-04. Alternatif: A modular monolith berlapis; B microservices tiga layanan; C tambah kode langsung. Keputusan: A. Rasional: skor tertimbang UTS 4,25 vs 3,30; sesuai platform dan tim. Konsekuensi: skala per modul tidak independen. Sumber: /adr/ADR-001.md.

**ADR-002: Event Bus Internal (Publish–Subscribe) dan cache — Diterima (11 November 2026, UTS); diperbarui 27 Desember 2026**

Konteks: QA-02 dan QA-03. Alternatif: tulis ganda; Event Bus + invalidasi; TTL saja. Keputusan: Event Bus + Cache-Aside. Rasional: prototipe U2 (0 s vs 60 s) dan U3. Konsekuensi: perlu event andal; cold start (U3). Sumber: /adr/ADR-002.md.

**ADR-003: State machine status nilai dan Log Audit append-only — Diterima (11 November 2026, UTS); diperbarui 27 Desember 2026**

Lihat Bab 5.2. Sumber: /adr/ADR-003.md.

**ADR-004: Otorisasi sisi server (RBAC) lintas modul — DIUSULKAN (27 Desember 2026) — menunggu persetujuan kelompok**

Konteks: CRN-03, CON-02. Alternatif: A otorisasi di UI saja; B RBAC sisi server di tiap modul; C RBAC terpusat sebagai komponen lintas modul. Keputusan (): C. Konsekuensi: titik pemeriksaan tunggal; perlu pemetaan peran ke platform \[DATA BELUM TERSEDIA\]. Sumber: /adr/ADR-004.md.

## Lampiran B. Bukti studi kasus

Bukti studi kasus. (a) Observasi layar sisi mahasiswa: halaman login siakad.umi.ac.id berlabel "Gamelan ERP Academic Support System"; menu Nilai Matakuliah (Nilai Lengkap, Nilai KHS, Nilai Akhir, Nilai Transkrip); halaman KHS dengan filter NPM/NIM, Tahun Akademik, Semester; halaman transkrip dengan SKS dan IPK. Tangkapan layar disimpan di folder /bukti pada repository dengan NPM, nama, dan nilai ditutup. Sisi dosen, pengesahan, dan notifikasi belum memiliki bukti langsung \[DATA BELUM TERSEDIA\].

\(b\) Wawancara singkat anonim (pernyataan responden, ringkasan): R-M (mahasiswa): KHS menampilkan nilai A sementara transkrip masih B+ (Basis Data, semester 4) selama sekitar dua minggu sampai dilaporkan ke bagian akademik; nilai kosong saat KRS dibuka memengaruhi batas SKS. R-M: sanggahan lewat WhatsApp ke dosen lalu formulir di prodi dengan bukti; tidak ada status di sistem sehingga bertanya berulang ke admin prodi. R-S (staf akademik): perubahan nilai memakai berita acara (alasan dan bukti), ditandatangani Kaprodi, disetujui Wakil Dekan bidang akademik, lalu operator membuka kunci dan mengubah nilai, 3–7 hari kerja; riwayat perubahan sebagian besar manual. R-M: KHS lambat pada hari pengumuman dan masa KRS dengan galat 504 dan logout; unduh transkrip PDF kadang gagal. Harapan: mahasiswa ingin status sanggahan yang dapat dilacak dan notifikasi; dosen ingin permohonan koreksi daring; staf ingin KHS/transkrip dari satu sumber, riwayat otomatis, dan server lebih kuat saat puncak.

\(c\) Metadata wawancara: jumlah responden, tanggal, dan metode \[DATA BELUM TERSEDIA — diisi kelompok\]. Wawancara UTS R1–R4 bersifat asumsi dan tidak dipakai sebagai bukti pada laporan ini.

\(d\) Hasil prototipe: /prototype/hasil/hasil_uji.json beserta kode /prototype.
