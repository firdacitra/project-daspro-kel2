
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
FILE_PEMBAYARAN = PROJECT_DIR / "Pembayaran" / "pembayaran.csv"


def baca_pembayaran():
    if not FILE_PEMBAYARAN.exists():
        print("File pembayaran tidak ditemukan!")
        return []

    try:
        with open(FILE_PEMBAYARAN, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except (OSError, csv.Error):
        print("Terjadi kesalahan saat membaca data pembayaran.")
        return []


def cari_riwayat(id_penghuni):
    data = baca_pembayaran()
    riwayat = []

    for pembayaran in data:
        if pembayaran["id_penghuni"].strip().lower() == id_penghuni.strip().lower():
            riwayat.append(pembayaran)

    return riwayat


def format_rupiah(nominal):
    try:
        nominal = int(float(nominal))
        return f"Rp{nominal:,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp0"
