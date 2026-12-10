
import csv
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE_PEMBAYARAN = os.path.join(FOLDER, "pembayaran.csv")

KOLOM_PEMBAYARAN = [
    "id_pembayaran",
    "id_penghuni",
    "nama_penghuni",
    "no_kamar",
    "jenis_pembayaran",
    "metode_pembayaran",
    "jumlah_bayar",
    "bulan",
    "tanggal_bayar",
    "status"
]


def siapkan_file():
    if not os.path.exists(FILE_PEMBAYARAN):
        with open(FILE_PEMBAYARAN, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=KOLOM_PEMBAYARAN
            )
            writer.writeheader()


def baca_pembayaran():
    siapkan_file()

    with open(FILE_PEMBAYARAN, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_pembayaran(data):
    with open(FILE_PEMBAYARAN, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_PEMBAYARAN
        )
        writer.writeheader()
        writer.writerows(data)


def generate_id():
    data = baca_pembayaran()

    nomor = 1

    for pembayaran in data:
        id_pembayaran = pembayaran["id_pembayaran"]

        if id_pembayaran.startswith("PB"):
            try:
                angka = int(id_pembayaran[2:])
                nomor = max(nomor, angka + 1)
            except ValueError:
                pass

    return f"PB{nomor:03d}"
