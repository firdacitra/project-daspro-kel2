import csv
import os
from datetime import datetime

FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE_PENGHUNI = os.path.join(FOLDER, "data_penghuni.csv")
FILE_KAMAR = os.path.join(
    os.path.dirname(FOLDER), "DataKamar", "kamar.csv"
)

KOLOM_PENGHUNI = [
    "id_penghuni",
    "nama",
    "no_hp",
    "ktp",
    "jenis_kelamin",
    "alamat_asal",
    "no_kamar",
    "tanggal_masuk",
    "tanggal_keluar",
    "status"
]


def siapkan_file():
    if not os.path.exists(FILE_PENGHUNI):
        with open(FILE_PENGHUNI, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM_PENGHUNI)
            writer.writeheader()


def baca_penghuni():
    siapkan_file()

    with open(FILE_PENGHUNI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_penghuni(data):
    with open(FILE_PENGHUNI, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=KOLOM_PENGHUNI)
        writer.writeheader()
        writer.writerows(data)


def baca_kamar():
    if not os.path.exists(FILE_KAMAR):
        return []

    with open(FILE_KAMAR, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_kamar(data):
    if not data:
        return

    kolom = list(data[0].keys())

    with open(FILE_KAMAR, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=kolom)
        writer.writeheader()
        writer.writerows(data)


def ubah_status_kamar(no_kamar, status):
    data_kamar = baca_kamar()

    for kamar in data_kamar:
        if kamar["nomor_kamar"].strip().lower() == no_kamar.strip().lower():
            kamar["status_ketersediaan"] = status
            simpan_kamar(data_kamar)
            return True

    return False


def kamar_tersedia(no_kamar):
    data_kamar = baca_kamar()

    for kamar in data_kamar:
        if kamar["nomor_kamar"].strip().lower() == no_kamar.strip().lower():
            return kamar["status_ketersediaan"].strip().lower() == "tersedia"

    return False


def kamar_terdaftar(no_kamar):
    data_kamar = baca_kamar()

    return any(
        kamar["nomor_kamar"].strip().lower() == no_kamar.strip().lower()
        for kamar in data_kamar
    )


def generate_id():
    data = baca_penghuni()
    nomor = 1

    for penghuni in data:
        id_penghuni = penghuni["id_penghuni"]

        if id_penghuni.startswith("PG"):
            try:
                angka = int(id_penghuni[2:])
                nomor = max(nomor, angka + 1)
            except ValueError:
                pass

    return f"PG{nomor:03d}"


def tanggal_valid(tanggal):
    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def tampilkan_tabel_penghuni(data):
    print("\n" + "=" * 145)
    print("                         DATA PENGHUNI TEMAN KOS")
    print("=" * 145)

    if not data:
        print("Data penghuni masih kosong.")
        return

    print(
        f"{'ID':<9}"
        f"{'NAMA':<20}"
        f"{'NO HP':<16}"
        f"{'NO KTP':<20}"
        f"{'JK':<12}"
        f"{'NO KAMAR':<12}"
        f"{'TGL MASUK':<13}"
        f"{'TGL KELUAR':<13}"
        f"{'STATUS':<12}"
    )

    print("-" * 145)

    for p in data:
        print(
            f"{p['id_penghuni']:<9}"
            f"{p['nama'][:18]:<20}"
            f"{p['no_hp']:<16}"
            f"{p['ktp']:<20}"
            f"{p['jenis_kelamin'][:10]:<12}"
            f"{p['no_kamar']:<12}"
            f"{p['tanggal_masuk']:<13}"
            f"{(p['tanggal_keluar'] or '-'):<13}"
            f"{p['status']:<12}"
        )

    print("=" * 145)
    print(f"Total data penghuni: {len(data)}")