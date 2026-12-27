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

Masalah utama arsitektural: bagaimana merancang arsitektur layanan nilai yang menjamin integritas dan jejak audit perubahan nilai, konsistensi KHS–transkrip, kinerja pada beban puncak, dan kemudahan perubahan. Rancangan dalam laporan ini adalah usulan (to-be) kelompok dan bukan implementasi SIAKAD saat ini.

## 1.2 Tujuan desain dan jenis proyek (Design Purpose)

| **Aspek**                 | **Isian**                                                                                                                                                                                                                                                                                                         |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tujuan desain**         | Menghasilkan Deskripsi Arsitektur Perangkat Lunak usulan untuk layanan nilai SIAKAD UMI dengan metode ADD 3.0, yang memenuhi skenario kualitas QA-01 sampai QA-04 dan dapat ditelusuri ke driver (use case, kualitas, kendala, concern).                                                                          |
| **Jenis proyek**          | Brownfield: perancangan ulang (usulan) atas layanan yang sudah berjalan di platform Gamelan ERP. Tim tidak mengakses kode sumber maupun server produksi SIAKAD.                                                                                                                                                   |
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
