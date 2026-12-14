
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
FILE_CSV = FOLDER / "properti.csv"
PROJECT_DIR = FOLDER.parent

FIELDNAMES = [
    "id_properti",
    "nama_kos",
    "alamat",
    "telepon_pemilik",
    "jumlah_lantai",
    "deskripsi"
]

FILE_RELASI = {
    "DataKamar": "kamar.csv",
    "DataPenghuni": "data_penghuni.csv",
    "DataFasilitas": "fasilitas.csv"
}


def baca_properti():
    if not FILE_CSV.exists() or FILE_CSV.stat().st_size == 0:
        return []

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {kolom: (row.get(kolom) or "") for kolom in FIELDNAMES}
            for row in reader
        ]


def tampilkan_tabel(data):
    judul = [
        "ID Properti",
        "Nama Kos",
        "Alamat",
        "Telepon Pemilik",
        "Jumlah Lantai",
        "Deskripsi"
    ]

    baris = []

    for properti in data:
        baris.append([
            (properti.get("id_properti") or ""),
            (properti.get("nama_kos") or ""),
            (properti.get("alamat") or ""),
            (properti.get("telepon_pemilik") or ""),
            (properti.get("jumlah_lantai") or ""),
            (properti.get("deskripsi") or "")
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


def pilih_properti(data):
    while True:
        tampilkan_tabel(data)

        cari = input(
            "\nMasukkan ID atau nama kos (Enter untuk kembali): "
        ).strip()

        if not cari:
            return None

        hasil = [
            p for p in data
            if (p.get("id_properti") or "").strip().lower() == cari.lower()
            or cari.lower() in (p.get("nama_kos") or "").strip().lower()
        ]

        if not hasil:
            print("\nData properti tidak ditemukan. Silakan cari lagi.")
            continue

        if len(hasil) == 1:
            return hasil[0]

        print("\nDitemukan beberapa properti:")
        tampilkan_tabel(hasil)

        while True:
            id_properti = input(
                "\nMasukkan ID properti yang ingin dihapus "
                "(Enter untuk mencari ulang): "
            ).strip().upper()

            if not id_properti:
                break

            properti = next(
                (
                    p for p in hasil
                    if (p.get("id_properti") or "").strip().upper() == id_properti
                ),
                None
            )

            if properti is not None:
                return properti

            print("ID properti tidak sesuai. Silakan masukkan ulang.")


def cek_relasi(id_properti):
    for folder, nama_file in FILE_RELASI.items():
        file_relasi = PROJECT_DIR / folder / nama_file

        if not file_relasi.exists() or file_relasi.stat().st_size == 0:
            continue

        try:
            with open(
                file_relasi, "r", newline="", encoding="utf-8-sig"
            ) as file:
                reader = csv.DictReader(file)

                if not reader.fieldnames or "id_properti" not in reader.fieldnames:
                    return (
                        True,
                        f"Kolom id_properti tidak ditemukan pada {folder}/{nama_file}"
                    )

                for baris in reader:
                    if (
                        (baris.get("id_properti") or "").strip().upper()
                        == (id_properti or "").strip().upper()
                    ):
                        return (
                            True,
                            f"Masih terdapat data terkait di {folder}/{nama_file}"
                        )

        except (OSError, csv.Error) as error:
            return True, f"Gagal memeriksa {folder}/{nama_file}: {error}"

    return False, ""


def simpan_data(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(data)


def hapus_properti():
    while True:
        print("\n========== HAPUS DATA PROPERTI ==========")

        data = baca_properti()

        if not data:
            print("Belum ada data properti.")
            return

        properti = pilih_properti(data)

        if properti is None:
            print("Kembali ke menu properti...")
            return

        print("\n========== DETAIL PROPERTI ==========")
        print(f"ID Properti     : {properti['id_properti']}")
        print(f"Nama Kos        : {properti['nama_kos']}")
        print(f"Alamat          : {properti['alamat']}")
        print(f"Telepon Pemilik : {properti['telepon_pemilik']}")
        print(f"Jumlah Lantai   : {properti['jumlah_lantai']}")
        print(f"Deskripsi       : {properti['deskripsi']}")

        ada_data, pesan = cek_relasi(properti["id_properti"])

        if ada_data:
            print("\nProperti tidak dapat dihapus!")
            print(f"Alasan: {pesan}")
            print("Hapus atau pindahkan data terkait terlebih dahulu.")

        else:
            print("\nPERINGATAN: Data yang dihapus tidak dapat dikembalikan!")

            while True:
                konfirmasi = input(
                    "\nApakah kamu yakin ingin menghapus properti ini? (y/n): "
                ).strip().lower()

                if konfirmasi in ["y", "n"]:
                    break

                print("Pilihan tidak valid! Masukkan y atau n.")

            if konfirmasi == "y":
                data = [
                    p for p in data
                    if (p.get("id_properti") or "").strip()
                    != (properti.get("id_properti") or "").strip()
                ]

                try:
                    simpan_data(data)
                    print("\nData properti berhasil dihapus!")
                except OSError as error:
                    print(f"\nGagal menghapus data properti: {error}")

            else:
                print("\nPenghapusan dibatalkan.")

        while True:
            ulang = input(
                "\nApakah ingin menghapus properti lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu properti...")
            break


if __name__ == "__main__":
    hapus_properti()
