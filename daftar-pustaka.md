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

**ADR-004: Otorisasi sisi server (RBAC) lintas modul(27 Desember 2026) — menunggu persetujuan kelompok**

Konteks: CRN-03, CON-02. Alternatif: A otorisasi di UI saja; B RBAC sisi server di tiap modul; C RBAC terpusat sebagai komponen lintas modul. Keputusan (usulan): C. Konsekuensi: titik pemeriksaan tunggal; perlu pemetaan peran ke platform 

## Lampiran B. Bukti studi kasus

Bukti studi kasus. (a) Observasi layar sisi mahasiswa: halaman login siakad.umi.ac.id berlabel "Gamelan ERP Academic Support System"; menu Nilai Matakuliah (Nilai Lengkap, Nilai KHS, Nilai Akhir, Nilai Transkrip); halaman KHS dengan filter NPM/NIM, Tahun Akademik, Semester; halaman transkrip dengan SKS dan IPK. Tangkapan layar disimpan di folder /bukti pada repository dengan NPM, nama, dan nilai ditutup. Sisi dosen, pengesahan, dan notifikasi belum memiliki bukti langsung.

\(b\) Wawancara singkat anonim (pernyataan responden, ringkasan): R-M (mahasiswa): KHS menampilkan nilai A sementara transkrip masih B+ (Basis Data, semester 4) selama sekitar dua minggu sampai dilaporkan ke bagian akademik; nilai kosong saat KRS dibuka memengaruhi batas SKS. R-M: sanggahan lewat WhatsApp ke dosen lalu formulir di prodi dengan bukti; tidak ada status di sistem sehingga bertanya berulang ke admin prodi. R-S (staf akademik): perubahan nilai memakai berita acara (alasan dan bukti), ditandatangani Kaprodi, disetujui Wakil Dekan bidang akademik, lalu operator membuka kunci dan mengubah nilai, 3–7 hari kerja; riwayat perubahan sebagian besar manual. R-M: KHS lambat pada hari pengumuman dan masa KRS dengan galat 504 dan logout; unduh transkrip PDF kadang gagal. Harapan: mahasiswa ingin status sanggahan yang dapat dilacak dan notifikasi; dosen ingin permohonan koreksi daring; staf ingin KHS/transkrip dari satu sumber, riwayat otomatis, dan server lebih kuat saat puncak.

