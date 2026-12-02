
import csv
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FILE_CSV = FOLDER / "fasilitas.csv"
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"

FIELDNAMES = [
    "id_fasilitas",
    "id_properti",
    "nama_fasilitas",
    "lokasi",
    "jumlah_unit",
    "kondisi",
    "status"
]


def siapkan_file():
    if not FILE_CSV.exists() or FILE_CSV.stat().st_size == 0:
        with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def cek_properti(id_properti):
    if not FILE_PROPERTI.exists():
        return False

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8-sig") as file:
        data = csv.DictReader(file)
        for properti in data:
            if properti["id_properti"].upper() == id_properti.upper():
                return True

    return False


def buat_id():
    siapkan_file()

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    nomor_terbesar = 0

    for fasilitas in data:
        try:
            nomor = int(fasilitas["id_fasilitas"][1:])
            nomor_terbesar = max(nomor_terbesar, nomor)
        except (ValueError, IndexError):
            continue

    return f"F{nomor_terbesar + 1:03d}"


def tambah_fasilitas():
    siapkan_file()

    print("\n========== TAMBAH FASILITAS ==========")

    id_properti = input("ID Properti       : ").strip().upper()

    if not cek_properti(id_properti):
        print("ID properti tidak ditemukan! Tambahkan properti terlebih dahulu.")
        return

    nama = input("Nama fasilitas    : ").strip()
    lokasi = input("Lokasi fasilitas  : ").strip()

    if not nama or not lokasi:
        print("Nama dan lokasi fasilitas wajib diisi!")
        return

    while True:
        jumlah = input("Jumlah unit       : ").strip()

        if jumlah.isdigit() and int(jumlah) > 0:
            break

        print("Jumlah unit harus berupa angka lebih dari 0!")

    print("\nPilih kondisi:")
    print("1. Baik")
    print("2. Rusak Ringan")
    print("3. Rusak Berat")

    pilihan_kondisi = input("Pilihan kondisi: ").strip()

    kondisi_dict = {
        "1": "Baik",
        "2": "Rusak Ringan",
        "3": "Rusak Berat"
    }

    if pilihan_kondisi not in kondisi_dict:
        print("Pilihan kondisi tidak valid!")
        return

    kondisi = kondisi_dict[pilihan_kondisi]

    print("\nPilih status:")
    print("1. Tersedia")
    print("2. Tidak Tersedia")

    pilihan_status = input("Pilihan status: ").strip()

    status_dict = {
        "1": "Tersedia",
        "2": "Tidak Tersedia"
    }

    if pilihan_status not in status_dict:
        print("Pilihan status tidak valid!")
        return

    status = status_dict[pilihan_status]

    fasilitas_baru = {
        "id_fasilitas": buat_id(),
        "id_properti": id_properti,
        "nama_fasilitas": nama,
        "lokasi": lokasi,
        "jumlah_unit": jumlah,
        "kondisi": kondisi,
        "status": status
    }

    with open(FILE_CSV, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(fasilitas_baru)

    print("\nFasilitas berhasil ditambahkan!")
    print(f"ID Fasilitas: {fasilitas_baru['id_fasilitas']}")


if __name__ == "__main__":
    tambah_fasilitas()
