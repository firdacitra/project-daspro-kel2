
import csv
from pathlib import Path
from datetime import datetime

FOLDER = Path(__file__).resolve().parent
FILE_CSV = FOLDER / "pengumuman.csv"

KOLOM = [
    "id_pengumuman",
    "judul",
    "isi",
    "tanggal_dibuat",
    "status"
]


def siapkan_file():
    if not FILE_CSV.exists() or FILE_CSV.stat().st_size == 0:
        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM)
            writer.writeheader()


def baca_pengumuman():
    siapkan_file()

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def simpan_pengumuman(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


def generate_id():
    data = baca_pengumuman()
    nomor_terbesar = 0

    for item in data:
        id_data = item.get("id_pengumuman", "")
        if id_data.startswith("UM") and id_data[2:].isdigit():
            nomor_terbesar = max(nomor_terbesar, int(id_data[2:]))

    return f"UM{nomor_terbesar + 1:03d}"


def tanggal_sekarang():
    return datetime.now().strftime("%Y-%m-%d")


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan + " (y/n): ").strip().lower()

        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        else:
            print("Masukkan y atau n.")
