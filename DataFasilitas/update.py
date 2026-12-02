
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


def cek_properti(id_properti):
    if not FILE_PROPERTI.exists():
        return False

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8-sig") as file:
        for properti in csv.DictReader(file):
            if properti["id_properti"].upper() == id_properti.upper():
                return True

    return False


def ubah_fasilitas():
    print("\n========== UBAH DATA FASILITAS ==========")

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

    print("\nTekan ENTER jika tidak ingin mengubah data.")
    print(f"ID Properti saat ini: {fasilitas['id_properti']}")

    id_properti = input("ID Properti baru    : ").strip().upper()
    nama = input("Nama fasilitas baru : ").strip()
    lokasi = input("Lokasi baru         : ").strip()

    while True:
        jumlah = input("Jumlah unit baru    : ").strip()

        if not jumlah:
            break

        if jumlah.isdigit() and int(jumlah) > 0:
            break

        print("Jumlah unit harus berupa angka lebih dari 0!")

    print("\nKondisi:")
    print("1. Baik")
    print("2. Rusak Ringan")
    print("3. Rusak Berat")

    pilihan_kondisi = input("Kondisi baru (ENTER untuk tetap): ").strip()

    kondisi_dict = {
        "1": "Baik",
        "2": "Rusak Ringan",
        "3": "Rusak Berat"
    }

    if pilihan_kondisi and pilihan_kondisi not in kondisi_dict:
        print("Pilihan kondisi tidak valid!")
        return

    print("\nStatus:")
    print("1. Tersedia")
    print("2. Tidak Tersedia")

    pilihan_status = input("Status baru (ENTER untuk tetap): ").strip()

    status_dict = {
        "1": "Tersedia",
        "2": "Tidak Tersedia"
    }

    if pilihan_status and pilihan_status not in status_dict:
        print("Pilihan status tidak valid!")
        return

    if id_properti:
        if not cek_properti(id_properti):
            print("ID properti tidak ditemukan!")
            return
        fasilitas["id_properti"] = id_properti

    if nama:
        fasilitas["nama_fasilitas"] = nama

    if lokasi:
        fasilitas["lokasi"] = lokasi

    if jumlah:
        fasilitas["jumlah_unit"] = jumlah

    if pilihan_kondisi:
        fasilitas["kondisi"] = kondisi_dict[pilihan_kondisi]

    if pilihan_status:
        fasilitas["status"] = status_dict[pilihan_status]

    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(data)

    print("\nData fasilitas berhasil diperbarui!")


if __name__ == "__main__":
    ubah_fasilitas()
