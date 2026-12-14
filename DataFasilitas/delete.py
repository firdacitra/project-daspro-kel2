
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


def simpan_fasilitas(data):
    fieldnames = [
        "id_fasilitas",
        "id_properti",
        "id_kamar",
        "nama_fasilitas",
        "lokasi",
        "jumlah_unit",
        "kondisi",
        "status"
    ]

    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def nama_properti(id_properti):
    for properti in baca_csv(FILE_PROPERTI):
        if properti["id_properti"] == id_properti:
            return properti["nama_kos"]

    return "Tidak ditemukan"


def nomor_kamar(id_kamar):
    for kamar in baca_csv(FILE_KAMAR):
        if kamar["id_kamar"] == id_kamar:
            return kamar["nomor_kamar"]

    return "Tidak ditemukan"


def tampilkan_tabel(data):
    if not data:
        print("\nBelum ada data fasilitas.")
        return

    print("\n" + "=" * 110)
    print("                         DATA FASILITAS KOS")
    print("=" * 110)

    print(
        f"{'ID':<8}"
        f"{'Properti':<23}"
        f"{'Kamar':<10}"
        f"{'Fasilitas':<22}"
        f"{'Jumlah':<10}"
        f"{'Kondisi':<20}"
        f"{'Status'}"
    )

    print("-" * 110)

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

    print("=" * 110)


def hapus_fasilitas():
    while True:
        data = baca_fasilitas()

        print("\n" + "=" * 50)
        print("             HAPUS DATA FASILITAS")
        print("=" * 50)

        if not data:
            print("Belum ada data fasilitas.")
            return

        tampilkan_tabel(data)

        id_fasilitas = input(
            "\nMasukkan ID fasilitas yang ingin dihapus (0 untuk batal): "
        ).strip().upper()

        if id_fasilitas == "0":
            print("Penghapusan dibatalkan.")
            return

        fasilitas = None

        for item in data:
            if item["id_fasilitas"].upper() == id_fasilitas:
                fasilitas = item
                break

        if fasilitas is None:
            print("ID fasilitas tidak ditemukan.")
            continue

        print("\nDETAIL FASILITAS YANG AKAN DIHAPUS")
        print("-" * 45)
        print(f"ID Fasilitas : {fasilitas['id_fasilitas']}")
        print(f"Properti     : {nama_properti(fasilitas['id_properti'])}")
        print(f"Nomor Kamar  : {nomor_kamar(fasilitas['id_kamar'])}")
        print(f"Nama         : {fasilitas['nama_fasilitas']}")
        print(f"Jumlah       : {fasilitas['jumlah_unit']}")
        print(f"Kondisi      : {fasilitas['kondisi']}")
        print(f"Status       : {fasilitas['status']}")

        konfirmasi = input(
            "\nYakin ingin menghapus fasilitas ini? (y/n): "
        ).strip().lower()

        if konfirmasi != "y":
            print("Penghapusan dibatalkan.")
        else:
            data_baru = [
                item for item in data
                if item["id_fasilitas"] != fasilitas["id_fasilitas"]
            ]

            simpan_fasilitas(data_baru)
            print("Fasilitas berhasil dihapus.")

        ulang = input(
            "\nHapus fasilitas lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            break


if __name__ == "__main__":
    hapus_fasilitas()
