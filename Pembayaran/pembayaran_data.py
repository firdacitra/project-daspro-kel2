import csv
import os

NAMA_FILE = "pembayaran.csv"
KOLOM = ["id_pembayaran", "id_kamar", "nama_penghuni", "jumlah_bayar", "bulan", "status"]


def path_pembayaran():
    lokasi_folder = os.path.dirname(__file__)
    return os.path.join(lokasi_folder, NAMA_FILE)


def baca_pembayaran():
    try:
        with open(path_pembayaran(), "r", newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


def simpan_pembayaran(daftar_pembayaran):
    with open(path_pembayaran(), "w", newline="") as file:
        penulis = csv.DictWriter(file, fieldnames=KOLOM)
        penulis.writeheader()
        penulis.writerows(daftar_pembayaran)