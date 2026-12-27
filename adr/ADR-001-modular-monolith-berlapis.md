# ADR-001: Modular monolith berlapis

- **Status:** Diterima (11 November 2026, UTS)
- **Driver:** CON-01, QA-04

## Konteks
Layanan nilai berjalan pada platform Gamelan ERP (bukti halaman login). Tim 5 orang tanpa akses kode produksi.

## Alternatif
A. Modular monolith berlapis. B. Microservices tiga layanan. C. Tambah kode langsung tanpa batas modul.

## Keputusan
Pilih A. Skor tertimbang UTS: A = 4,25 vs B = 3,30.

## Konsekuensi
Satu unit deploy dan batas modul jelas; skala per modul tidak independen.

## Bukti
Final Project Bab 3.2, Gambar 3.1 dan 4.2.

> Ini adalah usulan arsitektur kelompok, bukan implementasi SIAKAD UMI.
