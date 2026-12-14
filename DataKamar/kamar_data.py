
import csv
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FILE_KAMAR = FOLDER / "kamar.csv"

KOLOM = [
    "id_kamar",
    "id_properti",
    "nomor_kamar",
    "tipe_kamar",
    "harga_sewa",
    "status_ketersediaan"
]


def siapkan_file():
    if not FILE_KAMAR.exists() or FILE_KAMAR.stat().st_size == 0:
        with open(FILE_KAMAR, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM)
            writer.writeheader()


def baca_kamar():
    siapkan_file()

    with open(FILE_KAMAR, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {kolom: (row.get(kolom) or "") for kolom in KOLOM}
            for row in reader
        ]


def simpan_kamar(daftar_kamar):
    with open(FILE_KAMAR, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=KOLOM)
        writer.writeheader()

        for kamar in daftar_kamar:
            data = {
                kolom: (kamar.get(kolom) or "")
                for kolom in KOLOM
            }
            writer.writerow(data)
