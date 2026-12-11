import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
FILE_PEMBAYARAN = PROJECT_DIR / "Pembayaran" / "pembayaran.csv"

KOLOM_PEMBAYARAN = [
    "id_pembayaran",
    "id_penghuni",
    "nama_penghuni",
    "no_kamar",
    "jumlah_bayar",
    "bulan",
    "tanggal_bayar",
    "metode_pembayaran",
    "status"
]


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


def simpan_pembayaran(data):
    try:
        with open(FILE_PEMBAYARAN, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=KOLOM_PEMBAYARAN
            )
            writer.writeheader()
            writer.writerows(data)

        return True

    except OSError:
        print("Gagal menyimpan data pembayaran.")
        return False


def format_rupiah(nominal):
    try:
        nominal = int(float(nominal))
        return f"Rp{nominal:,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp0"
