import csv
import os

NAMA_FILE = "kamar.csv"
KOLOM = ["id_kamar", "nomor_kamar", "tipe_kamar", "harga_sewa", "status_ketersediaan"]

def path_kamar():
    lokasi_folder = os.path.dirname(__file__)
    return os.path.join(lokasi_folder, NAMA_FILE)

def baca_kamar():
    try:
        with open(path_kamar(), "r", newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return[]

def simpan_kamar(daftar_kamar):
    with open(path_kamar(), "w", newline="") as file:
        penulis = csv.DictWriter(file, fieldnames = KOLOM)
        penulis.writeheader()
        penulis.writerows(daftar_kamar)