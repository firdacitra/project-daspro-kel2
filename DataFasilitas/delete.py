
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "fasilitas.csv"

FIELDNAMES = [
    "id_fasilitas",
    "id_properti",
    "nama_fasilitas",
    "lokasi",
    "jumlah_unit",
    "kondisi",
    "status"
]


def hapus_fasilitas():
    print("\n========== HAPUS DATA FASILITAS ==========")

    if not FILE_CSV.exists():
        print("Belum ada data fasilitas.")
        return

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data fasilitas.")
        return

    id_fasilitas = input("Masukkan ID fasilitas: ").strip().upper()

    fasilitas = None

    for item in data:
        if item["id_fasilitas"].upper() == id_fasilitas:
            fasilitas = item
            break

    if fasilitas is None:
        print("Data fasilitas tidak ditemukan!")
        return

    print("\nData yang akan dihapus:")
    print(f"ID Fasilitas   : {fasilitas['id_fasilitas']}")
    print(f"Nama Fasilitas : {fasilitas['nama_fasilitas']}")
    print(f"ID Properti    : {fasilitas['id_properti']}")

    konfirmasi = input("\nYakin ingin menghapus? (y/n): ").strip().lower()

    if konfirmasi == "y":
        data.remove(fasilitas)

        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(data)

        print("\nData fasilitas berhasil dihapus!")
    else:
        print("\nPenghapusan dibatalkan.")


if __name__ == "__main__":
    hapus_fasilitas()
