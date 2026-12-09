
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
        return list(csv.DictReader(file))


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
            f"{properti['id_properti']:<10}"
            f"{properti['nama_kos']:<22}"
            f"{properti['alamat']:<30}"
            f"{properti['telepon_pemilik']:<18}"
            f"{properti['jumlah_lantai']:<10}"
            f"{properti['deskripsi']:<20}"
        )

    print("=" * 110)


def tambah_properti():
    siapkan_file()

    while True:
        # Tampilkan tabel sebelum input
        data = baca_properti()

        print("\n========== TAMBAH PROPERTI ==========")
        tampilkan_tabel(data)

        # Generate ID otomatis
        nomor_terbesar = 0

        for properti in data:
            try:
                nomor = int(properti["id_properti"][1:])
                nomor_terbesar = max(nomor_terbesar, nomor)
            except (ValueError, IndexError):
                continue

        id_properti = f"P{nomor_terbesar + 1:03d}"

        print("\n--- INPUT PROPERTI BARU ---")
        print(f"ID Properti           : {id_properti}")

        nama = input("Nama kos              : ").strip()
        alamat = input("Alamat                : ").strip()
        telepon = input("Nomor telepon pemilik : ").strip()

        if not nama or not alamat or not telepon:
            print("\nNama, alamat, dan telepon wajib diisi!")

        else:
            while True:
                lantai = input("Jumlah lantai         : ").strip()

                if lantai.isdigit() and int(lantai) > 0:
                    break

                print("Jumlah lantai harus berupa angka lebih dari 0!")

            deskripsi = input("Deskripsi kos         : ").strip()

            properti_baru = {
                "id_properti": id_properti,
                "nama_kos": nama,
                "alamat": alamat,
                "telepon_pemilik": telepon,
                "jumlah_lantai": lantai,
                "deskripsi": deskripsi
            }

            with open(FILE_CSV, "a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writerow(properti_baru)

            print(f"\nProperti berhasil ditambahkan!")
            print(f"ID Properti : {id_properti}")
            print(f"Nama Kos    : {nama}")

        # Perulangan tambah properti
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
