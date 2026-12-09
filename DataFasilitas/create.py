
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
        return False

    with open(
        FILE_PROPERTI, "r", newline="", encoding="utf-8-sig"
    ) as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data properti.")
        return False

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
    return True


def tambah_fasilitas():
    siapkan_file()

    while True:
        print("\n========== TAMBAH FASILITAS ==========")

        # Tampilkan fasilitas yang sudah tersimpan
        with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
            data = list(csv.DictReader(file))

        if data:
            tampilkan_tabel_fasilitas(data)
        else:
            print("Belum ada data fasilitas.")

        print("\n--- INPUT FASILITAS BARU ---")

        # Tampilkan daftar properti
        if not tampilkan_tabel_properti():
            return

        id_properti = input(
            "\nMasukkan ID Properti (Enter untuk kembali): "
        ).strip().upper()

        if not id_properti:
            print("Kembali ke menu fasilitas...")
            return

        if not cek_properti(id_properti):
            print("\nID properti tidak ditemukan!")
        else:
            nama = input("Nama fasilitas    : ").strip()
            lokasi = input("Lokasi fasilitas  : ").strip()

            if not nama or not lokasi:
                print("\nNama dan lokasi fasilitas wajib diisi!")

            else:
                while True:
                    jumlah = input("Jumlah unit       : ").strip()

                    if jumlah.isdigit() and int(jumlah) > 0:
                        break

                    print("Jumlah unit harus berupa angka lebih dari 0!")

                print("\nPilih kondisi:")
                print("1. Baik")
                print("2. Rusak Ringan")
                print("3. Rusak Berat")

                kondisi_dict = {
                    "1": "Baik",
                    "2": "Rusak Ringan",
                    "3": "Rusak Berat"
                }

                while True:
                    pilihan_kondisi = input("Pilihan kondisi: ").strip()

                    if pilihan_kondisi in kondisi_dict:
                        kondisi = kondisi_dict[pilihan_kondisi]
                        break

                    print("Pilihan kondisi tidak valid!")

                print("\nPilih status:")
                print("1. Tersedia")
                print("2. Tidak Tersedia")

                status_dict = {
                    "1": "Tersedia",
                    "2": "Tidak Tersedia"
                }

                while True:
                    pilihan_status = input("Pilihan status: ").strip()

                    if pilihan_status in status_dict:
                        status = status_dict[pilihan_status]
                        break

                    print("Pilihan status tidak valid!")

                fasilitas_baru = {
                    "id_fasilitas": buat_id(),
                    "id_properti": id_properti,
                    "nama_fasilitas": nama,
                    "lokasi": lokasi,
                    "jumlah_unit": jumlah,
                    "kondisi": kondisi,
                    "status": status
                }

                with open(
                    FILE_CSV, "a", newline="", encoding="utf-8"
                ) as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=FIELDNAMES
                    )
                    writer.writerow(fasilitas_baru)

                print("\nFasilitas berhasil ditambahkan!")
                print(f"ID Fasilitas : {fasilitas_baru['id_fasilitas']}")
                print(f"ID Properti  : {id_properti}")
                print(f"Nama         : {nama}")

        # Perulangan penambahan fasilitas
        while True:
            ulang = input(
                "\nApakah ingin menambahkan fasilitas lagi? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu fasilitas...")
            break


if __name__ == "__main__":
    tambah_fasilitas()
