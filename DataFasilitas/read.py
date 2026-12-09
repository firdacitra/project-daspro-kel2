
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "fasilitas.csv"
FILE_PROPERTI = Path(__file__).resolve().parent.parent / "DataProperti" / "properti.csv"


def tampilkan_tabel_fasilitas(data):
    judul = [
        "ID Fasilitas",
        "ID Properti",
        "Nama Fasilitas",
        "Lokasi",
        "Jumlah Unit",
        "Kondisi",
        "Status"
    ]

    baris = []

    for fasilitas in data:
        baris.append([
            fasilitas["id_fasilitas"],
            fasilitas["id_properti"],
            fasilitas["nama_fasilitas"],
            fasilitas["lokasi"],
            fasilitas["jumlah_unit"],
            fasilitas["kondisi"],
            fasilitas["status"]
        ])

    lebar = [len(teks) for teks in judul]

    for isi_baris in baris:
        for i in range(len(judul)):
            lebar[i] = max(lebar[i], len(str(isi_baris[i])))

    print()
    print(" | ".join(
        judul[i].ljust(lebar[i])
        for i in range(len(judul))
    ))

    print("-+-".join("-" * lebar[i] for i in range(len(judul))))

    for isi_baris in baris:
        print(" | ".join(
            str(isi_baris[i]).ljust(lebar[i])
            for i in range(len(judul))
        ))


def tampilkan_tabel_properti():
    print("\n========== DAFTAR PROPERTI KOS ==========")

    if not FILE_PROPERTI.exists():
        print("Belum ada data properti.")
        return

    with open(
        FILE_PROPERTI, "r", newline="", encoding="utf-8-sig"
    ) as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data properti.")
        return

    judul = [
        "ID Properti",
        "Nama Kos",
        "Alamat",
        "Telepon Pemilik",
        "Jumlah Lantai"
    ]

    baris = []

    for properti in data:
        baris.append([
            properti["id_properti"],
            properti["nama_kos"],
            properti["alamat"],
            properti["telepon_pemilik"],
            properti["jumlah_lantai"]
        ])

    lebar = [len(teks) for teks in judul]

    for isi_baris in baris:
        for i in range(len(judul)):
            lebar[i] = max(lebar[i], len(str(isi_baris[i])))

    print()
    print(" | ".join(
        judul[i].ljust(lebar[i])
        for i in range(len(judul))
    ))

    print("-+-".join("-" * lebar[i] for i in range(len(judul))))

    for isi_baris in baris:
        print(" | ".join(
            str(isi_baris[i]).ljust(lebar[i])
            for i in range(len(judul))
        ))

    print(f"\nTotal properti: {len(data)}")


def tampilkan_fasilitas():
    while True:
        print("\n========== DAFTAR FASILITAS ==========")
        print("1. Semua Fasilitas")
        print("2. Fasilitas Berdasarkan Properti")
        print("0. Kembali")

        pilihan = input("\nPilih menu (Enter untuk kembali): ").strip()

        if pilihan == "0" or pilihan == "":
            print("Kembali ke menu fasilitas...")
            return

        if not FILE_CSV.exists():
            print("Belum ada data fasilitas.")
            return

        with open(
            FILE_CSV, "r", newline="", encoding="utf-8-sig"
        ) as file:
            data = list(csv.DictReader(file))

        if not data:
            print("Belum ada data fasilitas.")
            return

        if pilihan == "1":
            print("\n========== SEMUA DATA FASILITAS ==========")

            tampilkan_tabel_fasilitas(data)
            print(f"\nTotal fasilitas: {len(data)}")

        elif pilihan == "2":
            tampilkan_tabel_properti()

            id_properti = input(
                "\nMasukkan ID Properti (Enter untuk kembali): "
            ).strip().upper()

            if not id_properti:
                continue

            hasil = [
                fasilitas for fasilitas in data
                if fasilitas["id_properti"].upper() == id_properti
            ]

            if not hasil:
                print("\nTidak ada fasilitas untuk properti tersebut!")
            else:
                print(f"\n========== FASILITAS PROPERTI {id_properti} ==========")
                tampilkan_tabel_fasilitas(hasil)
                print(f"\nTotal fasilitas: {len(hasil)}")

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    tampilkan_fasilitas()
