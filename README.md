# Sistem Fuzzy Logic Inference (Metode Sugeno) — Pemilihan 5 Restoran Terbaik

Program Python untuk memilih **5 restoran terbaik** dari data review restoran (`restoran (1).xlsx`) menggunakan metode **Fuzzy Sugeno (orde nol)** tanpa library Fuzzy Systems.

## Prasyarat
- Python 3.x
- Library `openpyxl` (hanya untuk membaca dan menulis file `.xlsx`):
  ```bash
  pip install openpyxl
  ```

## Persiapan File Input
- Pastikan file `restoran (1).xlsx` berada di folder yang sama dengan `fuzzy_restoran.py`.
- Struktur kolom pada baris ke-1 (header):
  - Kolom A: `id Pelanggan`
  - Kolom B: `Pelayanan`
  - Kolom C: `harga`

## Cara Menjalankan
Buka terminal di folder ini, lalu jalankan:
```bash
python fuzzy_restoran.py
```

## Output
- Menampilkan daftar **5 restoran terbaik** beserta skor kelayakannya di terminal.
- Menyimpan hasil ke file `peringkat.xlsx` di folder yang sama dengan kolom: `Peringkat`, `ID Restoran`, `Kualitas Servis`, `Harga`, dan `Skor Kelayakan`.
