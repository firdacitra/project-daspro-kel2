
# HELPER PROFIL PENGHUNI

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE_PENGHUNI = (
    PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"
)

KOLOM_PENGHUNI = [
    "id_penghuni",
    "nama",
    "no_hp",
    "ktp",
    "jenis_kelamin",
    "alamat_asal",
    "id_properti",
    "no_kamar",
    "tanggal_masuk",
    "tanggal_keluar",
    "status"
]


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
                print("[GAGAL] Header file data penghuni tidak ditemukan.")
                return []

            return list(reader)

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Terjadi kesalahan saat membaca data: {error}")
        return []


def simpan_penghuni(data):
    try:
        with open(
            FILE_PENGHUNI,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=KOLOM_PENGHUNI,
                extrasaction="ignore"
            )

            writer.writeheader()
            writer.writerows(data)

        return True

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Tidak dapat menyimpan data penghuni: {error}")
        return False


def cari_penghuni(id_penghuni):
    id_penghuni = str(id_penghuni).strip().lower()

    data = baca_penghuni()

    for penghuni in data:
        id_data = penghuni.get("id_penghuni", "").strip().lower()

        if id_data == id_penghuni:
            return penghuni

    return None
