
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"


def ubah_properti():
    print("\n========== UBAH DATA PROPERTI ==========")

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

    print("\nTekan ENTER jika tidak ingin mengubah data.")

    nama = input("Nama kos baru        : ").strip()
    alamat = input("Alamat baru          : ").strip()
    telepon = input("Telepon pemilik baru : ").strip()

    while True:
        lantai = input("Jumlah lantai baru   : ").strip()

        if not lantai:
            break

        if lantai.isdigit() and int(lantai) > 0:
            break

        print("Jumlah lantai harus berupa angka lebih dari 0!")

    deskripsi = input("Deskripsi baru       : ").strip()

    if nama:
        properti["nama_kos"] = nama
    if alamat:
        properti["alamat"] = alamat
    if telepon:
        properti["telepon_pemilik"] = telepon
    if lantai:
        properti["jumlah_lantai"] = lantai
    if deskripsi:
        properti["deskripsi"] = deskripsi

    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "id_properti",
            "nama_kos",
            "alamat",
            "telepon_pemilik",
            "jumlah_lantai",
            "deskripsi"
        ])
        writer.writeheader()
        writer.writerows(data)

    print("\nData properti berhasil diperbarui!")


if __name__ == "__main__":
    ubah_properti()
