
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

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"

FIELDNAMES = [
    "id_properti",
    "nama_kos",
    "alamat",
    "telepon_pemilik",
    "jumlah_lantai",
    "deskripsi"
]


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
                "\nMasukkan ID properti yang ingin diubah "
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


def input_telepon_lama(telepon_lama):
    while True:
        telepon = input(
            f"Telepon pemilik [{telepon_lama}]: "
        ).strip()

        if not telepon:
            return telepon_lama

        if not telepon.isdigit():
            print("Nomor telepon hanya boleh berisi angka!")

        elif not 11 <= len(telepon) <= 13:
            print("Nomor telepon harus terdiri dari 11–13 digit!")

        else:
            return telepon


def input_lantai_lama(lantai_lama):
    while True:
        lantai = input(
            f"Jumlah lantai [{lantai_lama}]: "
        ).strip()

        if not lantai:
            return lantai_lama

        if lantai.isdigit() and int(lantai) > 0:
            return lantai

        print("Jumlah lantai harus berupa angka lebih dari 0!")


def simpan_data(data):
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(data)


def ubah_properti():
    while True:
        print("\n========== UBAH DATA PROPERTI ==========")

        data = baca_properti()

        if not data:
            print("Belum ada data properti.")
            return

        properti = pilih_properti(data)

        if properti is None:
            print("Kembali ke menu properti...")
            return

        print("\n========== DATA PROPERTI DIPILIH ==========")
        print(f"ID Properti : {properti['id_properti']}")
        print(f"Nama Kos    : {properti['nama_kos']}")

        print("\nTekan ENTER jika tidak ingin mengubah data.")

        nama = input(
            f"Nama kos [{properti['nama_kos']}]: "
        ).strip()

        alamat = input(
            f"Alamat [{properti['alamat']}]: "
        ).strip()

        telepon = input_telepon_lama(properti["telepon_pemilik"])
        lantai = input_lantai_lama(properti["jumlah_lantai"])

        deskripsi = input(
            f"Deskripsi [{properti['deskripsi']}]: "
        ).strip()

        perubahan = {}

        if nama:
            perubahan["nama_kos"] = nama

        if alamat:
            perubahan["alamat"] = alamat

        if telepon != properti["telepon_pemilik"]:
            perubahan["telepon_pemilik"] = telepon

        if lantai != properti["jumlah_lantai"]:
            perubahan["jumlah_lantai"] = lantai

        if deskripsi:
            perubahan["deskripsi"] = deskripsi

        if not perubahan:
            print("\nTidak ada data yang diubah!")

        else:
            print("\n========== KONFIRMASI PERUBAHAN ==========")

            for kolom, nilai_baru in perubahan.items():
                print(
                    f"{kolom.replace('_', ' ').title()} : "
                    f"{properti[kolom]} -> {nilai_baru}"
                )

            while True:
                konfirmasi = input(
                    "\nSimpan perubahan? (y/n): "
                ).strip().lower()

                if konfirmasi in ["y", "n"]:
                    break

                print("Pilihan tidak valid! Masukkan y atau n.")

            if konfirmasi == "y":
                properti.update(perubahan)

                try:
                    simpan_data(data)
                    print("\nData properti berhasil diperbarui!")
                except OSError as error:
                    print(f"\nGagal menyimpan perubahan: {error}")

            else:
                print("\nPerubahan dibatalkan.")

        while True:
            ulang = input(
                "\nApakah ingin mengubah properti lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu properti...")
            break


if __name__ == "__main__":
    ubah_properti()
