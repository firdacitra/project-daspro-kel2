
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
FILE_PEMBAYARAN = PROJECT_DIR / "Pembayaran" / "pembayaran.csv"


def baca_pembayaran():
    if not FILE_PEMBAYARAN.exists():
        print("File pembayaran tidak ditemukan!")
        return []

    try:
        with open(
            FILE_PEMBAYARAN,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or "id_penghuni" not in reader.fieldnames:
                print("Format kolom file pembayaran tidak sesuai!")
                return []

            return list(reader)

    except (OSError, csv.Error, UnicodeError):
        print("Terjadi kesalahan saat membaca data pembayaran.")
        return []


def cari_riwayat(id_penghuni):
    data = baca_pembayaran()
    riwayat = []

    for pembayaran in data:
        id_data = (pembayaran.get("id_penghuni") or "").strip()

        if id_data.lower() == str(id_penghuni).strip().lower():
            riwayat.append(pembayaran)

    # Urutkan berdasarkan tanggal pembayaran terbaru.
    # Tagihan yang belum dibayar (tanggal kosong) berada di bagian bawah.
    riwayat.sort(
        key=lambda pembayaran: (
            pembayaran.get("tanggal_bayar") or ""
        ),
        reverse=True
    )

    return riwayat


def format_rupiah(nominal):
    try:
        nominal = int(float(nominal))
        return f"Rp{nominal:,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp0"
