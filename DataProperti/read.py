
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"


def tampilkan_properti():
    print("\n========== DAFTAR PROPERTI ==========")

    if not FILE_CSV.exists():
        print("Belum ada data properti.")
        return

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data properti.")
        return

    for properti in data:
        print("-------------------------------------")
        print(f"ID Properti       : {properti['id_properti']}")
        print(f"Nama Kos          : {properti['nama_kos']}")
        print(f"Alamat            : {properti['alamat']}")
        print(f"Telepon Pemilik   : {properti['telepon_pemilik']}")
        print(f"Jumlah Lantai     : {properti['jumlah_lantai']}")
        print(f"Deskripsi         : {properti['deskripsi']}")

    print("-------------------------------------")
    print(f"Total properti: {len(data)}")


if __name__ == "__main__":
    tampilkan_properti()
