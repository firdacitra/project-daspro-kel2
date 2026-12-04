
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


def hapus_properti():
    print("\n========== HAPUS DATA PROPERTI ==========")

    if not FILE_CSV.exists():
        print("Belum ada data properti.")
        return

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data properti.")
        return

    id_properti = input("Masukkan ID properti: ").strip().upper()

    properti = None

    for item in data:
        if item["id_properti"].upper() == id_properti:
            properti = item
            break

    if properti is None:
        print("Data properti tidak ditemukan!")
        return

    print(f"\nNama kos: {properti['nama_kos']}")

    konfirmasi = input("Yakin ingin menghapus? (y/n): ").strip().lower()

    if konfirmasi == "y":
        data.remove(properti)

        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(data)

        print("Data properti berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")


if __name__ == "__main__":
    hapus_properti()
