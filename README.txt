Cara Menjalankan Program Sistem Fuzzy Pemilihan 5 Restoran Terbaik
===================================================================

1. Prasyarat:
   - Python 3.x sudah terpasang.
   - Library `openpyxl` terpasang (hanya untuk membaca/menulis file .xlsx).
     Jika belum terpasang, jalankan perintah:
       pip install openpyxl

2. Persiapan File Input:
   - Pastikan file data input (`restoran (1).xlsx`) berada di folder yang sama
     dengan `fuzzy_restoran.py`.
   - Format kolom pada baris ke-1 (header):
     Kolom A: id Pelanggan | Kolom B: Pelayanan | Kolom C: harga

3. Menjalankan Program:
   Buka terminal / Command Prompt di folder ini, lalu jalankan:
     python fuzzy_restoran.py

4. Output:
   - Program akan menampilkan daftar 5 restoran terbaik di terminal.
   - Hasil juga otomatis disimpan ke file `peringkat.xlsx` di folder yang sama
     dengan kolom: Peringkat, ID Restoran, Kualitas Servis, Harga, Skor Kelayakan.
