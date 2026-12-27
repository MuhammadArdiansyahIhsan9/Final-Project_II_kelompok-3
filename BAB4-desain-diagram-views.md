BAB IV

# Desain arsitektur dan views

## 4.1 Ikhtisar struktur dan views

Arsitektur usulan adalah modular monolith berlapis (Presentasi, Logika Aplikasi, Data) dengan gaya tambahan Publish–Subscribe melalui Event Bus Internal. Modul Pengesahan Nilai memiliki state machine status nilai dan menjadi satu-satunya jalur tulis; Log Audit Nilai bersifat append-only; Cache KHS-Transkrip melayani Modul KHS dan Modul Transkrip. Seluruh gambar adalah rancangan usulan kelompok (bukan implementasi SIAKAD) dan diberi nomor yang sama dengan sumber di folder diagram pada repository. Pendekatan view mengikuti 4+1 \[5\] dan UML 2.5.1 \[6\].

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

*Gambar 4.8 Activity diagram proses sanggahan dan revisi • UC-06, UC-07 • Usulan (to-be); proses saat ini memakai berita acara (R-S).*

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
