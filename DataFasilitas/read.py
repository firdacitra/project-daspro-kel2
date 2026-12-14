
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

FOLDER = Path(__file__).resolve().parent
FILE_CSV = FOLDER / "fasilitas.csv"
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"
FILE_KAMAR = FOLDER.parent / "DataKamar" / "kamar.csv"


def baca_csv(file_path):
    if not file_path.exists():
        return []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def baca_fasilitas():
    return baca_csv(FILE_CSV)


def baca_properti():
    return baca_csv(FILE_PROPERTI)


def baca_kamar():
    return baca_csv(FILE_KAMAR)


def nama_properti(id_properti):
    for properti in baca_properti():
        if properti["id_properti"] == id_properti:
            return properti["nama_kos"]

    return "Tidak ditemukan"


def nomor_kamar(id_kamar):
    for kamar in baca_kamar():
        if kamar["id_kamar"] == id_kamar:
            return kamar["nomor_kamar"]

    return "Tidak ditemukan"


def tampilkan_tabel(data):
    if not data:
        print("\nBelum ada data fasilitas.")
        return

    print("\n" + "=" * 115)
    print("                         DATA FASILITAS KOS")
    print("=" * 115)

    print(
        f"{'ID':<8}"
        f"{'Properti':<23}"
        f"{'Kamar':<10}"
        f"{'Nama Fasilitas':<22}"
        f"{'Jumlah':<10}"
        f"{'Kondisi':<20}"
        f"{'Status'}"
    )

    print("-" * 115)

    for item in data:
        print(
            f"{item['id_fasilitas']:<8}"
            f"{nama_properti(item['id_properti']):<23}"
            f"{nomor_kamar(item['id_kamar']):<10}"
            f"{item['nama_fasilitas']:<22}"
            f"{item['jumlah_unit']:<10}"
            f"{item['kondisi']:<20}"
            f"{item['status']}"
        )

    print("=" * 115)


def tampilkan_fasilitas():
    while True:
        print("\n" + "=" * 50)
        print("              LIHAT DATA FASILITAS")
        print("=" * 50)
        print("1. Lihat Semua Fasilitas")
        print("2. Lihat Berdasarkan Properti")
        print("0. Kembali")
        print("=" * 50)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            data = baca_fasilitas()
            tampilkan_tabel(data)

        elif pilihan == "2":
            data_properti = baca_properti()

            if not data_properti:
                print("\nData properti belum tersedia.")
                continue

            print("\nDAFTAR PROPERTI")
            print("-" * 50)

            for properti in data_properti:
                print(
                    f"{properti['id_properti']} - "
                    f"{properti['nama_kos']}"
                )

            id_properti = input(
                "\nMasukkan ID properti (0 untuk batal): "
            ).strip()

            if id_properti == "0":
                continue

            properti_ditemukan = any(
                p["id_properti"].upper() == id_properti.upper()
                for p in data_properti
            )

            if not properti_ditemukan:
                print("ID properti tidak ditemukan.")
                continue

            hasil = [
                item for item in baca_fasilitas()
                if item["id_properti"].upper() == id_properti.upper()
            ]

            tampilkan_tabel(hasil)

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

        input("\nTekan Enter untuk kembali...")


if __name__ == "__main__":
    tampilkan_fasilitas()
