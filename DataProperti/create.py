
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


def tambah_properti():
    siapkan_file()

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    nomor_terbesar = 0

    for properti in data:
        try:
            nomor = int(properti["id_properti"][1:])
            nomor_terbesar = max(nomor_terbesar, nomor)
        except (ValueError, IndexError):
            continue

    id_properti = f"P{nomor_terbesar + 1:03d}"

    print("\n========== TAMBAH PROPERTI ==========")

    nama = input("Nama kos              : ").strip()
    alamat = input("Alamat                : ").strip()
    telepon = input("Nomor telepon pemilik : ").strip()

    if not nama or not alamat or not telepon:
        print("Nama, alamat, dan telepon wajib diisi!")
        return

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

        if FILE_CSV.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(properti_baru)

    print(f"\nProperti berhasil ditambahkan! ID: {id_properti}")


if __name__ == "__main__":
    tambah_properti()
