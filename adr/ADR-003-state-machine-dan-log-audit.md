# ADR-003: State machine status nilai dan Log Audit append-only

- **Status:** Diterima (11 November 2026, UTS); diperbarui 27 Desember 2026
- **Driver:** QA-01, CRN-01

## Konteks
Perubahan nilai saat ini lewat berita acara dan operator; riwayat sebagian manual (R-S).

## Alternatif
A. Kolom status + trigger DB. B. State machine di modul + log append-only. C. Event sourcing.

## Keputusan
Pilih B: Modul Pengesahan Nilai satu-satunya jalur tulis; log berantai hash.

## Konsekuensi
Jejak audit andal; modul lain tidak boleh menulis nilai; penegakan di DB belum dirancang.

## Bukti
Prototipe U1: 2000 operasi, 154 diterima, 154 catatan audit (100%), 0 perubahan terkunci lolos.

> Ini adalah usulan arsitektur kelompok, bukan implementasi SIAKAD UMI.
