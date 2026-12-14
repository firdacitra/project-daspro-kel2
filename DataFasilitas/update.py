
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


def pilih_properti():
    data = baca_csv(FILE_PROPERTI)

    if not data:
        print("\nData properti belum tersedia.")
        return None

    print("\nDAFTAR PROPERTI")
    print("-" * 50)

    for item in data:
        print(f"{item['id_properti']} - {item['nama_kos']}")

    while True:
        pilihan = input("\nMasukkan ID properti: ").strip()

        for item in data:
            if item["id_properti"].upper() == pilihan.upper():
                return item

        print("ID properti tidak ditemukan. Silakan coba lagi.")


def pilih_kamar(id_properti):
    data = [
        kamar for kamar in baca_csv(FILE_KAMAR)
        if kamar["id_properti"] == id_properti
    ]

    if not data:
        print("\nTidak ada kamar pada properti ini.")
        return None

    print("\nDAFTAR KAMAR")
    print("-" * 65)
    print(f"{'ID Kamar':<15}{'Nomor':<15}{'Tipe':<15}{'Status'}")
    print("-" * 65)

    for kamar in data:
        print(
            f"{kamar['id_kamar']:<15}"
            f"{kamar['nomor_kamar']:<15}"
            f"{kamar['tipe_kamar']:<15}"
            f"{kamar['status_ketersediaan']}"
        )

    while True:
        pilihan = input("\nMasukkan ID kamar: ").strip()

        for kamar in data:
            if kamar["id_kamar"] == pilihan:
                return kamar

        print("ID kamar tidak ditemukan. Silakan coba lagi.")


def pilih_fasilitas(data):
    while True:
        id_fasilitas = input(
            "\nMasukkan ID fasilitas yang ingin diubah (0 untuk batal): "
        ).strip().upper()

        if id_fasilitas == "0":
            return None

        for item in data:
            if item["id_fasilitas"].upper() == id_fasilitas:
                return item

        print("ID fasilitas tidak ditemukan. Silakan coba lagi.")


def ubah_fasilitas():
    while True:
        data = baca_fasilitas()

        print("\n" + "=" * 50)
        print("              UBAH DATA FASILITAS")
        print("=" * 50)

        if not data:
            print("Belum ada data fasilitas.")
            return

        tampilkan_tabel(data)

        fasilitas = pilih_fasilitas(data)

        if fasilitas is None:
            return

        print("\nDATA FASILITAS TERPILIH")
        print("-" * 45)
        print(f"ID Fasilitas : {fasilitas['id_fasilitas']}")
        print(f"Properti     : {nama_properti(fasilitas['id_properti'])}")
        print(f"Nomor Kamar  : {nomor_kamar(fasilitas['id_kamar'])}")
        print(f"Nama         : {fasilitas['nama_fasilitas']}")
        print(f"Jumlah       : {fasilitas['jumlah_unit']}")
        print(f"Kondisi      : {fasilitas['kondisi']}")
        print(f"Status       : {fasilitas['status']}")

        print("\nPILIH DATA YANG INGIN DIUBAH")
        print("1. Properti dan Kamar")
        print("2. Nama Fasilitas")
        print("3. Jumlah Unit")
        print("4. Kondisi")
        print("5. Status")
        print("0. Batal")

        pilihan = input("\nPilih menu: ").strip()

        if pilihan == "1":
            properti = pilih_properti()

            if properti is None:
                continue

            kamar = pilih_kamar(properti["id_properti"])

            if kamar is None:
                continue

            fasilitas["id_properti"] = properti["id_properti"]
            fasilitas["id_kamar"] = kamar["id_kamar"]
            fasilitas["lokasi"] = f"Kamar {kamar['nomor_kamar']}"

        elif pilihan == "2":
            nama = input("Nama fasilitas baru: ").strip()

            if not nama:
                print("Nama fasilitas tidak boleh kosong.")
                continue

            fasilitas["nama_fasilitas"] = nama

        elif pilihan == "3":
            try:
                jumlah = int(input("Jumlah unit baru: "))

                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0.")
                    continue

                fasilitas["jumlah_unit"] = str(jumlah)

            except ValueError:
                print("Jumlah harus berupa angka.")
                continue

        elif pilihan == "4":
            kondisi = [
                "Baik",
                "Rusak Ringan",
                "Rusak Berat",
                "Perlu Diganti"
            ]

            print("\nPILIH KONDISI")
            for i, item in enumerate(kondisi, 1):
                print(f"{i}. {item}")

            try:
                nomor = int(input("Pilihan: "))

                if not 1 <= nomor <= len(kondisi):
                    print("Pilihan tidak tersedia.")
                    continue

                fasilitas["kondisi"] = kondisi[nomor - 1]

            except ValueError:
                print("Masukkan angka yang valid.")
                continue

        elif pilihan == "5":
            print("\n1. Aktif")
            print("2. Tidak Aktif")

            status = input("Pilih status: ").strip()

            if status == "1":
                fasilitas["status"] = "Aktif"
            elif status == "2":
                fasilitas["status"] = "Tidak Aktif"
            else:
                print("Pilihan tidak valid.")
                continue

        elif pilihan == "0":
            print("Perubahan dibatalkan.")
            return

        else:
            print("Pilihan tidak valid.")
            continue

        print("\nDATA SETELAH PERUBAHAN")
        tampilkan_tabel([fasilitas])

        konfirmasi = input(
            "\nSimpan perubahan? (y/n): "
        ).strip().lower()

        if konfirmasi == "y":
            simpan_fasilitas(data)
            print("Data fasilitas berhasil diperbarui.")
        else:
            print("Perubahan dibatalkan.")

        ulang = input(
            "\nUbah fasilitas lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            break


if __name__ == "__main__":
    ubah_fasilitas()
