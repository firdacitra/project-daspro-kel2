#helper

import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE_PENGHUNI = PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"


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


def cari_penghuni(id_penghuni):
    data = baca_penghuni()

    for penghuni in data:
        if penghuni["id_penghuni"].strip().lower() == id_penghuni.strip().lower():
            return penghuni

    return None