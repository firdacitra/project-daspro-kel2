
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"

FIELDNAMES = [
    "id_properti",
    "nama_kos",
    "alamat",
    "telepon_pemilik",
    "jumlah_lantai",
    "deskripsi"
]


def siapkan_file():
    if not FILE_CSV.exists() or FILE_CSV.stat().st_size == 0:
        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def baca_properti():
    siapkan_file()

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {kolom: (row.get(kolom) or "") for kolom in FIELDNAMES}
            for row in reader
        ]


def tampilkan_tabel(data):
    print("\n" + "=" * 110)
    print("                              DAFTAR DATA PROPERTI")
    print("=" * 110)

    if not data:
        print("Belum ada data properti.")
        print("=" * 110)
        return

    print(
        f"{'ID':<10}"
        f"{'NAMA KOS':<22}"
        f"{'ALAMAT':<30}"
        f"{'TELEPON':<18}"
        f"{'LANTAI':<10}"
        f"{'DESKRIPSI':<20}"
    )

    print("-" * 110)

    for properti in data:
        print(
            f"{(properti.get('id_properti') or ''):<10}"
            f"{(properti.get('nama_kos') or ''):<22}"
            f"{(properti.get('alamat') or ''):<30}"
            f"{(properti.get('telepon_pemilik') or ''):<18}"
            f"{(properti.get('jumlah_lantai') or ''):<10}"
            f"{(properti.get('deskripsi') or ''):<20}"
        )

    print("=" * 110)


def input_nama():
    while True:
        nama = input("Nama kos              : ").strip()

        if nama:
            return nama

        print("Nama kos wajib diisi!")


def input_alamat():
    while True:
        alamat = input("Alamat                : ").strip()

        if alamat:
            return alamat

        print("Alamat wajib diisi!")


def input_telepon():
    while True:
        telepon = input("Nomor telepon pemilik : ").strip()

        if not telepon.isdigit():
            print("Nomor telepon hanya boleh berisi angka!")

        elif not 11 <= len(telepon) <= 13:
            print("Nomor telepon harus terdiri dari 11–13 digit!")

        else:
            return telepon


def input_lantai():
    while True:
        lantai = input("Jumlah lantai         : ").strip()

        if lantai.isdigit() and int(lantai) > 0:
            return lantai

        print("Jumlah lantai harus berupa angka lebih dari 0!")


def generate_id_properti(data):
    nomor_terbesar = 0

    for properti in data:
        id_lama = (properti.get("id_properti") or "").strip()

        if id_lama.startswith("P"):
            try:
                nomor = int(id_lama[1:])
                nomor_terbesar = max(nomor_terbesar, nomor)
            except ValueError:
                continue

    return f"P{nomor_terbesar + 1:03d}"


def tambah_properti():
    siapkan_file()

    while True:
        data = baca_properti()

        print("\n========== TAMBAH PROPERTI ==========")
        tampilkan_tabel(data)

        id_properti = generate_id_properti(data)

        print("\n--- INPUT PROPERTI BARU ---")
        print(f"ID Properti           : {id_properti}")

        nama = input_nama()
        alamat = input_alamat()
        telepon = input_telepon()
        lantai = input_lantai()
        deskripsi = input("Deskripsi kos         : ").strip()

        properti_baru = {
            "id_properti": id_properti,
            "nama_kos": nama,
            "alamat": alamat,
            "telepon_pemilik": telepon,
            "jumlah_lantai": lantai,
            "deskripsi": deskripsi
        }

        try:
            with open(FILE_CSV, "a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writerow(properti_baru)

            print("\nProperti berhasil ditambahkan!")
            print(f"ID Properti : {id_properti}")
            print(f"Nama Kos    : {nama}")

        except OSError as error:
            print(f"\nGagal menyimpan data properti: {error}")

        print("\n----------------------------------------")

        while True:
            ulang = input(
                "Apakah ingin menambahkan properti lagi? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu properti...")
            break


if __name__ == "__main__":
    tambah_properti()