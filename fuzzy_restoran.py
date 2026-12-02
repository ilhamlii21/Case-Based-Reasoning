"""
Sistem Fuzzy Logic Inference (Metode Sugeno) untuk Pemilihan 5 Restoran Terbaik
Tugas Case Based Reasoning - Kecerdasan Buatan (S1 Rekayasa Perangkat Lunak)

Catatan:
- Proses fuzzification, inferensi, dan defuzzification dibangun manual tanpa library Fuzzy.
- Library `openpyxl` hanya digunakan untuk membaca dan menulis file Excel (.xlsx).
"""

import openpyxl

# Nama file input dan output (sesuaikan jika nama file berbeda)
FILE_INPUT = "restoran (1).xlsx"
FILE_OUTPUT = "peringkat.xlsx"


# ==============================================================================
# 1. MEMBACA DATA DARI FILE
# ==============================================================================
def baca_data(nama_file):
    """Membaca data restoran dari file .xlsx menjadi list of dictionary."""
    wb = openpyxl.load_workbook(nama_file)
    sheet = wb.active

    data_restoran = []
    # Mulai dari baris ke-2 untuk melewati header (ID, Kualitas Servis, Harga)
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if row[0] is None:
            continue
        data_restoran.append({
            "id": row[0],
            "servis": float(row[1]),
            "harga": float(row[2]),
        })
    return data_restoran


# ==============================================================================
# 2. FUZZIFICATION
# ==============================================================================
def trapesium(x, a, b, c, d):
    """Fungsi keanggotaan trapesium."""
    if x <= a or x >= d:
        return 0.0
    elif b <= x <= c:
        return 1.0
    elif a < x < b:
        return (x - a) / (b - a)
    else:  # c < x < d
        return (d - x) / (d - c)


def segitiga(x, a, b, c):
    """Fungsi keanggotaan segitiga."""
    if x <= a or x >= c:
        return 0.0
    elif x == b:
        return 1.0
    elif a < x < b:
        return (x - a) / (b - a)
    else:  # b < x < c
        return (c - x) / (c - b)


def fuzzification(servis, harga):
    """
    Mengubah nilai crisp (servis & harga) menjadi nilai keanggotaan fuzzy.
    - Kualitas Servis (1 - 100): Buruk, Cukup, Baik
    - Harga (25000 - 55000): Murah, Sedang, Mahal
    """
    # Keanggotaan Kualitas Servis
    fuzzy_servis = {
        "buruk": trapesium(servis, 0, 1, 30, 50),
        "cukup": segitiga(servis, 35, 55, 75),
        "baik": trapesium(servis, 60, 80, 100, 101),
    }

    # Keanggotaan Harga
    fuzzy_harga = {
        "murah": trapesium(harga, 24999, 25000, 32000, 38000),
        "sedang": segitiga(harga, 34000, 40000, 46000),
        "mahal": trapesium(harga, 42000, 48000, 55000, 55001),
    }

    return fuzzy_servis, fuzzy_harga


# ==============================================================================
# 3. INFERENSI (METODE SUGENO)
# ==============================================================================
# Nilai singleton output untuk masing-masing kategori kelayakan
NILAI_OUTPUT = {
    "tidak_layak": 25.0,
    "cukup_layak": 50.0,
    "layak": 75.0,
    "sangat_layak": 100.0,
}

# Aturan inferensi: (servis, harga) -> kategori kelayakan
ATURAN = {
    ("baik", "murah"): "sangat_layak",
    ("baik", "sedang"): "layak",
    ("baik", "mahal"): "cukup_layak",
    ("cukup", "murah"): "layak",
    ("cukup", "sedang"): "cukup_layak",
    ("cukup", "mahal"): "tidak_layak",
    ("buruk", "murah"): "cukup_layak",
    ("buruk", "sedang"): "tidak_layak",
    ("buruk", "mahal"): "tidak_layak",
}


def inferensi(fuzzy_servis, fuzzy_harga):
    """
    Menerapkan aturan IF-THEN dengan operator AND (min).
    Mengembalikan list pasangan (alpha_predikat, nilai_singleton_z).
    """
    hasil_aturan = []
    for (kat_servis, kat_harga), kat_output in ATURAN.items():
        alpha = min(fuzzy_servis[kat_servis], fuzzy_harga[kat_harga])
        if alpha > 0:
            z = NILAI_OUTPUT[kat_output]
            hasil_aturan.append((alpha, z))
    return hasil_aturan


# ==============================================================================
# 4. DEFUZZIFICATION (WEIGHTED AVERAGE)
# ==============================================================================
def defuzzification(hasil_aturan):
    """Menghitung skor kelayakan akhir menggunakan Weighted Average."""
    if not hasil_aturan:
        return 0.0

    pembilang = sum(alpha * z for alpha, z in hasil_aturan)
    penyebut = sum(alpha for alpha, _ in hasil_aturan)
    return pembilang / penyebut if penyebut != 0 else 0.0


# ==============================================================================
# 5. MENYIMPAN OUTPUT KE FILE
# ==============================================================================
def simpan_output(daftar_terbaik, nama_file):
    """Menyimpan 5 restoran terbaik ke file .xlsx."""
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.title = "5 Restoran Terbaik"

    # Header
    sheet.append(["Peringkat", "ID Restoran", "Kualitas Servis", "Harga", "Skor Kelayakan"])

    # Isi data
    for peringkat, item in enumerate(daftar_terbaik, start=1):
        sheet.append([
            peringkat,
            item["id"],
            item["servis"],
            item["harga"],
            round(item["skor"], 2),
        ])

    wb.save(nama_file)


# ==============================================================================
# PROGRAM UTAMA
# ==============================================================================
def main():
    print(f"Membaca data dari '{FILE_INPUT}'...")
    data = baca_data(FILE_INPUT)

    # Proses setiap restoran
    hasil = []
    for item in data:
        f_servis, f_harga = fuzzification(item["servis"], item["harga"])
        aturan_aktif = inferensi(f_servis, f_harga)
        skor = defuzzification(aturan_aktif)

        hasil.append({
            "id": item["id"],
            "servis": item["servis"],
            "harga": item["harga"],
            "skor": skor,
        })

    # Urutkan dari skor tertinggi ke terendah, ambil 5 terbaik
    hasil.sort(key=lambda x: x["skor"], reverse=True)
    lima_terbaik = hasil[:5]

    # Tampilkan di terminal
    print("\n=== 5 RESTORAN TERBAIK ===")
    print(f"{'No':<4} {'ID':<8} {'Servis':<10} {'Harga':<12} {'Skor':<8}")
    print("-" * 44)
    for i, item in enumerate(lima_terbaik, start=1):
        print(f"{i:<4} {str(item['id']):<8} {item['servis']:<10.1f} {item['harga']:<12.0f} {item['skor']:<8.2f}")

    # Simpan ke Excel
    simpan_output(lima_terbaik, FILE_OUTPUT)
    print(f"\nHasil berhasil disimpan ke '{FILE_OUTPUT}'.")


if __name__ == "__main__":
    main()
