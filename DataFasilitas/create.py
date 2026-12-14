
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

FIELDNAMES = [
    "id_fasilitas",
    "id_properti",
    "id_kamar",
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


def baca_csv(file_path):
    if not file_path.exists():
        return []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def baca_fasilitas():
    siapkan_file()
    return baca_csv(FILE_CSV)


def baca_properti():
    return baca_csv(FILE_PROPERTI)


def baca_kamar():
    return baca_csv(FILE_KAMAR)


def simpan_fasilitas(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(data)


def buat_id(data):
    nomor_terbesar = 0

    for item in data:
        try:
            nomor = int(item["id_fasilitas"].replace("F", ""))
            nomor_terbesar = max(nomor_terbesar, nomor)
        except (ValueError, KeyError):
            continue

    return f"F{nomor_terbesar + 1:03d}"


def tampilkan_properti():
    data = baca_properti()

    if not data:
        print("\nBelum ada data properti.")
        return

    print("\n" + "=" * 75)
    print("DAFTAR PROPERTI KOS")
    print("=" * 75)
    print(f"{'ID Properti':<15}{'Nama Kos':<25}{'Alamat'}")
    print("-" * 75)

    for item in data:
        print(
            f"{item['id_properti']:<15}"
            f"{item['nama_kos']:<25}"
            f"{item['alamat']}"
        )


def pilih_properti():
    data = baca_properti()

    if not data:
        print("\nData properti belum tersedia.")
        return None

    while True:
        tampilkan_properti()
        id_properti = input("\nMasukkan ID properti (0 untuk batal): ").strip()

        if id_properti == "0":
            return None

        for item in data:
            if item["id_properti"].upper() == id_properti.upper():
                return item

        print("ID properti tidak ditemukan. Silakan coba lagi.")


def pilih_kamar(id_properti):
    data = [
        kamar for kamar in baca_kamar()
        if kamar["id_properti"] == id_properti
    ]

    if not data:
        print("\nBelum ada kamar pada properti ini.")
        return None

    print("\n" + "=" * 65)
    print("DAFTAR KAMAR")
    print("=" * 65)
    print(f"{'ID Kamar':<15}{'Nomor Kamar':<18}{'Tipe':<15}{'Status'}")
    print("-" * 65)

    for kamar in data:
        print(
            f"{kamar['id_kamar']:<15}"
            f"{kamar['nomor_kamar']:<18}"
            f"{kamar['tipe_kamar']:<15}"
            f"{kamar['status_ketersediaan']}"
        )

    while True:
        id_kamar = input("\nMasukkan ID kamar (0 untuk batal): ").strip()

        if id_kamar == "0":
            return None

        for kamar in data:
            if kamar["id_kamar"] == id_kamar:
                return kamar

        print("ID kamar tidak ditemukan. Silakan coba lagi.")


def input_jumlah():
    while True:
        try:
            jumlah = int(input("Jumlah unit fasilitas: "))

            if jumlah > 0:
                return jumlah

            print("Jumlah harus lebih dari 0.")

        except ValueError:
            print("Masukkan angka yang valid.")


def tambah_fasilitas():
    siapkan_file()

    print("\n" + "=" * 55)
    print("           TAMBAH FASILITAS KOS")
    print("=" * 55)

    properti = pilih_properti()

    if properti is None:
        print("Penambahan fasilitas dibatalkan.")
        return

    kamar = pilih_kamar(properti["id_properti"])

    if kamar is None:
        print("Penambahan fasilitas dibatalkan.")
        return

    nama = input("\nNama fasilitas: ").strip()

    while not nama:
        print("Nama fasilitas tidak boleh kosong.")
        nama = input("Nama fasilitas: ").strip()

    jumlah = input_jumlah()

    kondisi = [
        "Baik",
        "Rusak Ringan",
        "Rusak Berat",
        "Perlu Diganti"
    ]

    print("\nKondisi fasilitas:")
    for i, item in enumerate(kondisi, 1):
        print(f"{i}. {item}")

    while True:
        try:
            pilihan = int(input("Pilih kondisi: "))

            if 1 <= pilihan <= len(kondisi):
                kondisi_pilihan = kondisi[pilihan - 1]
                break

            print("Pilihan tidak tersedia.")

        except ValueError:
            print("Masukkan angka yang valid.")

    data = baca_fasilitas()
    id_baru = buat_id(data)

    fasilitas_baru = {
        "id_fasilitas": id_baru,
        "id_properti": properti["id_properti"],
        "id_kamar": kamar["id_kamar"],
        "nama_fasilitas": nama,
        "lokasi": f"Kamar {kamar['nomor_kamar']}",
        "jumlah_unit": str(jumlah),
        "kondisi": kondisi_pilihan,
        "status": "Aktif"
    }

    print("\nRINCIAN FASILITAS BARU")
    print("-" * 45)
    print(f"ID Fasilitas : {id_baru}")
    print(f"Properti     : {properti['nama_kos']}")
    print(f"Kamar        : {kamar['nomor_kamar']}")
    print(f"Nama         : {nama}")
    print(f"Jumlah       : {jumlah}")
    print(f"Kondisi      : {kondisi_pilihan}")

    konfirmasi = input("\nSimpan fasilitas? (y/n): ").strip().lower()

    if konfirmasi == "y":
        data.append(fasilitas_baru)
        simpan_fasilitas(data)
        print(f"\nFasilitas berhasil ditambahkan dengan ID {id_baru}.")
    else:
        print("\nPenambahan fasilitas dibatalkan.")


if __name__ == "__main__":
    tambah_fasilitas()
