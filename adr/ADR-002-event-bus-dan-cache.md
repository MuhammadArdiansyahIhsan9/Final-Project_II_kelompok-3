# ADR-002: Event Bus Internal (Publish–Subscribe) dan Cache-Aside

- **Status:** Diterima (11 November 2026, UTS); diperbarui 27 Desember 2026
- **Driver:** QA-02, QA-03

## Konteks
Responden melaporkan KHS dan transkrip berbeda sekitar dua minggu dan akses lambat saat puncak (pernyataan responden).

## Alternatif
A. Tulis ke tabel terpisah. B. Event Bus + invalidasi cache. C. Cache TTL saja.

## Keputusan
Pilih B dengan Cache-Aside (TTL 60 detik, asumsi).

## Konsekuensi
Perlu event andal; cold start tetap lambat.

## Bukti
Prototipe U2: selisih 0 s (event) vs 60 s (hanya TTL). U3: cold p95 2.10 s, hit 60%; cache hangat p95 0.00 s.

> Ini adalah usulan arsitektur kelompok, bukan implementasi SIAKAD UMI.
