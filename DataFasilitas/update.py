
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


def ubah_fasilitas():
    while True:
        print("\n========== UBAH DATA FASILITAS ==========")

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

        # Tampilkan tabel fasilitas
        tampilkan_tabel_fasilitas(data)

        cari = input(
            "\nMasukkan ID atau nama fasilitas (Enter untuk kembali): "
        ).strip()

        if not cari:
            print("Kembali ke menu fasilitas...")
            return

        # Cari berdasarkan ID atau nama
        hasil = [
            f for f in data
            if f["id_fasilitas"].lower() == cari.lower()
            or cari.lower() in f["nama_fasilitas"].lower()
        ]

        if not hasil:
            print("\nData fasilitas tidak ditemukan!")

        else:
            if len(hasil) > 1:
                print("\nDitemukan beberapa fasilitas:")
                tampilkan_tabel_fasilitas(hasil)

                id_fasilitas = input(
                    "\nMasukkan ID fasilitas yang ingin diubah: "
                ).strip().upper()

                fasilitas = next(
                    (
                        f for f in hasil
                        if f["id_fasilitas"].upper() == id_fasilitas
                    ),
                    None
                )

                if fasilitas is None:
                    print("ID fasilitas tidak sesuai dengan hasil pencarian!")
                    continue

            else:
                fasilitas = hasil[0]

            print("\n========== DATA FASILITAS DIPILIH ==========")
            print(f"ID Fasilitas   : {fasilitas['id_fasilitas']}")
            print(f"Nama Fasilitas : {fasilitas['nama_fasilitas']}")
            print(f"ID Properti    : {fasilitas['id_properti']}")

            print("\nTekan ENTER jika tidak ingin mengubah data.")

            # Tampilkan daftar properti
            tampilkan_tabel_properti()

            id_properti = input(
                f"\nID Properti [{fasilitas['id_properti']}]: "
            ).strip().upper()

            nama = input(
                f"Nama fasilitas [{fasilitas['nama_fasilitas']}]: "
            ).strip()

            lokasi = input(
                f"Lokasi [{fasilitas['lokasi']}]: "
            ).strip()

            while True:
                jumlah = input(
                    f"Jumlah unit [{fasilitas['jumlah_unit']}]: "
                ).strip()

                if not jumlah:
                    break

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
                pilihan_kondisi = input(
                    f"Kondisi [{fasilitas['kondisi']}] (ENTER untuk tetap): "
                ).strip()

                if not pilihan_kondisi:
                    break

                if pilihan_kondisi in kondisi_dict:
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
                pilihan_status = input(
                    f"Status [{fasilitas['status']}] (ENTER untuk tetap): "
                ).strip()

                if not pilihan_status:
                    break

                if pilihan_status in status_dict:
                    break

                print("Pilihan status tidak valid!")

            # Menyimpan perubahan sementara
            perubahan = {}

            if id_properti:
                if not cek_properti(id_properti):
                    print("\nID properti tidak ditemukan!")
                    perubahan = None
                else:
                    perubahan["id_properti"] = id_properti

            if perubahan is not None:
                if nama:
                    perubahan["nama_fasilitas"] = nama

                if lokasi:
                    perubahan["lokasi"] = lokasi

                if jumlah:
                    perubahan["jumlah_unit"] = jumlah

                if pilihan_kondisi:
                    perubahan["kondisi"] = kondisi_dict[pilihan_kondisi]

                if pilihan_status:
                    perubahan["status"] = status_dict[pilihan_status]

                if not perubahan:
                    print("\nTidak ada data yang diubah!")

                else:
                    print("\n========== KONFIRMASI PERUBAHAN ==========")

                    for kolom, nilai_baru in perubahan.items():
                        print(
                            f"{kolom.replace('_', ' ').title()} : "
                            f"{fasilitas[kolom]} -> {nilai_baru}"
                        )

                    while True:
                        konfirmasi = input(
                            "\nSimpan perubahan? (y/n): "
                        ).strip().lower()

                        if konfirmasi in ["y", "n"]:
                            break

                        print("Pilihan tidak valid! Masukkan y atau n.")

                    if konfirmasi == "y":
                        fasilitas.update(perubahan)

                        with open(
                            FILE_CSV, "w", newline="", encoding="utf-8"
                        ) as file:
                            writer = csv.DictWriter(
                                file,
                                fieldnames=FIELDNAMES
                            )
                            writer.writeheader()
                            writer.writerows(data)

                        print("\nData fasilitas berhasil diperbarui!")

                    else:
                        print("\nPerubahan dibatalkan.")

        # Perulangan ubah fasilitas
        while True:
            ulang = input(
                "\nApakah ingin mengubah fasilitas lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu fasilitas...")
            break


if __name__ == "__main__":
    ubah_fasilitas()
