# Materi Slide Presentasi — Case Based Reasoning (Fuzzy Logic)

> **Catatan untuk pembuat PPT:** Durasi presentasi maksimal **5 menit** (target 6–8 slide, padat dan visual).

---

## Slide 1: Judul & Identitas
- **Judul:** Sistem Fuzzy Logic Inference (Metode Sugeno) untuk Pemilihan 5 Restoran Terbaik di Kota Bandung
- **Mata Kuliah:** Kecerdasan Buatan (Case Based Reasoning)
- **Anggota Kelompok:**
  - Berlian Seva Astryana (`2311104067`)
  - Ilham Lii Assidaq (`2311104068`)
- **Kelas:** *(isi kelas Anda)*
- **Program Studi / Fakultas:** S1 Rekayasa Perangkat Lunak — Universitas Telkom Purwokerto

---

## Slide 2: Uraian Masalah & Data
- **Permasalahan:** Memilih 5 restoran terbaik dari **100 data review** berdasarkan dua atribut yang bersifat samar (*fuzzy*):
  - **Kualitas Servis** (`1–100`, semakin tinggi semakin baik)
  - **Harga** (`Rp25.000–Rp55.000`, semakin tinggi semakin mahal)
- **Batasan Program:**
  - Dibangun dengan **Python** tanpa library Fuzzy Systems (fuzzifikasi, inferensi, defuzzifikasi ditulis manual).
  - `openpyxl` hanya digunakan untuk membaca `restoran (1).xlsx` dan menyimpan `peringkat.xlsx`.

---

## Slide 3: Desain Fungsi Keanggotaan Input
- **Kualitas Servis (1–100):**
  - `Buruk` (trapesium): `0, 1, 30, 50`
  - `Cukup` (segitiga): `35, 55, 75`
  - `Baik` (trapesium): `60, 80, 100, 101`
- **Harga (Rp25.000–Rp55.000):**
  - `Murah` (trapesium): `24999, 25000, 32000, 38000`
  - `Sedang` (segitiga): `34000, 40000, 46000`
  - `Mahal` (trapesium): `42000, 48000, 55000, 55001`
- *(Sisipkan gambar grafik fungsi keanggotaan dari laporan)*

---

## Slide 4: Aturan Inferensi & Defuzzifikasi (Sugeno Orde Nol)
- **9 Aturan IF–THEN** (operator `AND` = `min`):
  - `Baik` + `Murah` → **Sangat Layak** (`100`)
  - `Baik` + `Sedang` / `Cukup` + `Murah` → **Layak** (`75`)
  - `Baik` + `Mahal` / `Cukup` + `Sedang` / `Buruk` + `Murah` → **Cukup Layak** (`50`)
  - `Cukup` + `Mahal` / `Buruk` + `Sedang` / `Buruk` + `Mahal` → **Tidak Layak** (`25`)
- **Defuzzifikasi:** *Weighted Average* $z = \frac{\sum (\alpha_i \times z_i)}{\sum \alpha_i}$

---

## Slide 5: Hasil Program (5 Restoran Terbaik)
- *(Sisipkan screenshot terminal hasil running `fuzzy_restoran.py`)*

| Peringkat | ID Restoran | Kualitas Servis | Harga (Rp) | Skor Kelayakan |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 78 | 86 | 27.315 | 100,00 |
| 2 | 86 | 84 | 29.811 | 100,00 |
| 3 | 55 | 76 | 34.027 | 99,83 |
| 4 | 25 | 94 | 34.513 | 96,79 |
| 5 | 13 | 79 | 35.119 | 93,01 |

---

## Slide 6: Analisis & Kesimpulan
- **Analisis:**
  - ID 78 dan ID 86 mendapat skor sempurna (`100,00`) karena memenuhi `servis ≥ 80` dan `25.000 ≤ harga ≤ 32.000`.
  - Pengurutan dilakukan murni berdasarkan skor tertinggi (`reverse=True`) tanpa *tie-breaker* tambahan.
  - Kelima restoran terbaik memiliki servis tinggi (`76–94`) dan harga terjangkau (`Rp27.315–Rp35.119`).
- **Kesimpulan:** Sistem Fuzzy Sugeno manual berhasil memilih 5 restoran terbaik secara konsisten dan menyimpannya ke `peringkat.xlsx`.
