
# HELPER DASHBOARD PENGHUNI

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE_PENGHUNI = (
    PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"
)


def baca_penghuni():
    if not FILE_PENGHUNI.exists():
        print("[GAGAL] File data penghuni tidak ditemukan!")
        return []

    try:
        with open(
            FILE_PENGHUNI,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("[GAGAL] File data penghuni tidak memiliki header.")
                return []

            return [
                {k: (v or "") for k, v in row.items() if k is not None}
                for row in reader
            ]

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Tidak dapat membaca data penghuni: {error}")
        return []


def cari_penghuni(id_penghuni):
    data = baca_penghuni()

    id_penghuni = str(id_penghuni).strip().lower()

    for penghuni in data:
        id_data = (penghuni.get("id_penghuni") or "").strip().lower()

        if id_data == id_penghuni:
            return penghuni

    return None
