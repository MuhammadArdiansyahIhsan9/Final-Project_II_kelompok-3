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
