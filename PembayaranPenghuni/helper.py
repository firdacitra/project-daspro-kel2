
# HELPER PEMBAYARAN PENGHUNI

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE_PEMBAYARAN = (
    PROJECT_DIR / "Pembayaran" / "pembayaran.csv"
)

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
        print("[GAGAL] File pembayaran tidak ditemukan!")
        return []

    try:
        with open(
            FILE_PEMBAYARAN,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("[GAGAL] Header file pembayaran tidak ditemukan.")
                return []

            return list(reader)

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Tidak dapat membaca data pembayaran: {error}")
        return []


def simpan_pembayaran(data):
    try:
        with open(
            FILE_PEMBAYARAN,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=KOLOM_PEMBAYARAN,
                extrasaction="ignore"
            )

            writer.writeheader()
            writer.writerows(data)

        return True

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Tidak dapat menyimpan pembayaran: {error}")
        return False


def format_rupiah(nominal):
    try:
        angka = int(float(nominal))
        return "Rp" + f"{angka:,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Tidak valid"
