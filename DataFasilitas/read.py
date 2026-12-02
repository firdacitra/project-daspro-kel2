
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "fasilitas.csv"


def tampilkan_fasilitas():
    print("\n========== DAFTAR FASILITAS ==========")

    if not FILE_CSV.exists():
        print("Belum ada data fasilitas.")
        return

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data fasilitas.")
        return

    for fasilitas in data:
        print("-------------------------------------")
        print(f"ID Fasilitas    : {fasilitas['id_fasilitas']}")
        print(f"ID Properti     : {fasilitas['id_properti']}")
        print(f"Nama Fasilitas  : {fasilitas['nama_fasilitas']}")
        print(f"Lokasi          : {fasilitas['lokasi']}")
        print(f"Jumlah Unit     : {fasilitas['jumlah_unit']}")
        print(f"Kondisi         : {fasilitas['kondisi']}")
        print(f"Status          : {fasilitas['status']}")

    print("-------------------------------------")
    print(f"Total fasilitas: {len(data)}")


if __name__ == "__main__":
    tampilkan_fasilitas()
