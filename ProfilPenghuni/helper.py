import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
FILE_PENGHUNI = PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"

KOLOM_PENGHUNI = [
    "id_penghuni",
    "nama",
    "no_hp",
    "ktp",
    "jenis_kelamin",
    "alamat_asal",
    "no_kamar",
    "tanggal_masuk",
    "tanggal_keluar",
    "status"
]


def baca_penghuni():
    if not FILE_PENGHUNI.exists():
        print("File data penghuni tidak ditemukan!")
        return []

    try:
        with open(FILE_PENGHUNI, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except (OSError, csv.Error):
        print("Terjadi kesalahan saat membaca data penghuni.")
        return []


def simpan_penghuni(data):
    try:
        with open(FILE_PENGHUNI, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM_PENGHUNI)
            writer.writeheader()
            writer.writerows(data)

        return True

    except OSError:
        print("Gagal menyimpan perubahan data penghuni.")
        return False


def cari_penghuni(id_penghuni):
    data = baca_penghuni()

    for penghuni in data:
        if penghuni["id_penghuni"].strip().lower() == id_penghuni.strip().lower():
            return penghuni

    return None