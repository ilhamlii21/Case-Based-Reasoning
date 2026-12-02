# Dokumentasi Struktur Kode `fuzzy_restoran.py`

Dokumen ini menjelaskan struktur dan alur kerja program [fuzzy_restoran.py](fuzzy_restoran.py) dari atas ke bawah.

---

## 1. Import & Konfigurasi Awal
- `import openpyxl` — Library eksternal yang **hanya** digunakan untuk membaca file Excel input dan menulis file Excel output.
- `FILE_INPUT = "restoran (1).xlsx"` — Nama file data masukan (100 data review restoran).
- `FILE_OUTPUT = "peringkat.xlsx"` — Nama file hasil peringkat 5 restoran terbaik.

---

## 2. Membaca Data (`baca_data`)
```python
def baca_data(nama_file):
```
- Membuka workbook Excel dengan `openpyxl.load_workbook(nama_file)` dan mengambil sheet aktif.
- Melakukan iterasi mulai baris ke-2 (`min_row=2`) untuk melewati baris header.
- Mengubah setiap baris menjadi dictionary `{"id": ..., "servis": float(...), "harga": float(...)}` dan mengumpulkannya ke dalam list `data_restoran`.

---

## 3. Fuzzification (`trapesium`, `segitiga`, `fuzzification`)
- **`trapesium(x, a, b, c, d)`**: Menghitung derajat keanggotaan kurva trapesium (bernilai `1.0` di antara `b` dan `c`, `0.0` di luar `[a, d]`, dan linear di lereng naik/turun).
- **`segitiga(x, a, b, c)`**: Menghitung derajat keanggotaan kurva segitiga (bernilai `1.0` di puncak `b`, `0.0` di luar `[a, c]`, dan linear di kedua sisi).
- **`fuzzification(servis, harga)`**:
  - Mengubah nilai crisp `servis` (1–100) menjadi derajat keanggotaan `buruk`, `cukup`, `baik`.
  - Mengubah nilai crisp `harga` (25.000–55.000) menjadi derajat keanggotaan `murah`, `sedang`, `mahal`.
  - Mengembalikan dua dictionary: `(fuzzy_servis, fuzzy_harga)`.

---

## 4. Inferensi (`NILAI_OUTPUT`, `ATURAN`, `inferensi`)
- **`NILAI_OUTPUT`**: Nilai singleton output metode Sugeno orde nol:
  - `tidak_layak`: `25.0`
  - `cukup_layak`: `50.0`
  - `layak`: `75.0`
  - `sangat_layak`: `100.0`
- **`ATURAN`**: Kamus 9 aturan `IF (servis, harga) THEN kelayakan`.
- **`inferensi(fuzzy_servis, fuzzy_harga)`**:
  - Mengiterasi seluruh 9 aturan.
  - Menghitung *firing strength* ($\alpha$) menggunakan operator `min(fuzzy_servis[...], fuzzy_harga[...])`.
  - Jika $\alpha > 0$, menyimpan pasangan `(alpha, z)` ke dalam list `hasil_aturan`.

---

## 5. Defuzzification (`defuzzification`)
```python
def defuzzification(hasil_aturan):
```
- Menghitung skor kelayakan akhir menggunakan metode **Weighted Average**:
  $$z = \frac{\sum (\alpha_i \times z_i)}{\sum \alpha_i}$$
- Jika tidak ada aturan yang aktif (`hasil_aturan` kosong atau penyebut `0`), mengembalikan `0.0`.

---

## 6. Menyimpan Output (`simpan_output`)
```python
def simpan_output(daftar_terbaik, nama_file):
```
- Membuat workbook Excel baru dengan sheet `"5 Restoran Terbaik"`.
- Menulis header: `Peringkat`, `ID Restoran`, `Kualitas Servis`, `Harga`, `Skor Kelayakan`.
- Menulis 5 baris restoran terbaik (skor dibulatkan 2 angka desimal) lalu menyimpannya ke `peringkat.xlsx`.

---

## 7. Program Utama (`main`)
- Memanggil `baca_data(FILE_INPUT)` untuk memuat data.
- Melakukan loop untuk setiap restoran: `fuzzification` → `inferensi` → `defuzzification`.
- Mengurutkan seluruh hasil berdasarkan `skor` tertinggi ke terendah (`reverse=True`) dan mengambil 5 teratas (`hasil[:5]`).
- Menampilkan tabel 5 restoran terbaik di terminal dan memanggil `simpan_output()` untuk menyimpannya ke `peringkat.xlsx`.
