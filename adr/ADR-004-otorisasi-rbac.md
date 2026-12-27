# ADR-004: Otorisasi sisi server (RBAC) lintas modul

- **Status:** DIUSULKAN (27 Desember 2026) — menunggu persetujuan kelompok
- **Driver:** CRN-03, CON-02

## Konteks
Data nilai pribadi; mahasiswa hanya melihat nilainya sendiri.

## Alternatif
A. Otorisasi di UI saja. B. RBAC di tiap modul. C. RBAC terpusat sebagai komponen lintas modul.

## Keputusan
Usulan: C.

## Konsekuensi
Titik pemeriksaan tunggal; pemetaan peran ke platform [DATA BELUM TERSEDIA].

## Bukti
Prototipe: peran salah ditolak (uji_unit.py).

> Ini adalah usulan arsitektur kelompok, bukan implementasi SIAKAD UMI.
