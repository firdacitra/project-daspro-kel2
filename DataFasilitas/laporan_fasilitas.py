
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

import csv
from pathlib import Path
from datetime import datetime

FOLDER = Path(__file__).resolve().parent

FILE_LAPORAN = FOLDER / "laporan_fasilitas.csv"
FILE_FASILITAS = FOLDER / "fasilitas.csv"
FILE_PENGHUNI = FOLDER.parent / "DataPenghuni" / "data_penghuni.csv"
FILE_KAMAR = FOLDER.parent / "DataKamar" / "kamar.csv"

KOLOM_LAPORAN = [
    "id_laporan",
    "id_fasilitas",
    "id_penghuni",
    "tanggal_laporan",
    "deskripsi",
    "status",
    "catatan_admin"
]


def siapkan_file():
    if not FILE_LAPORAN.exists() or FILE_LAPORAN.stat().st_size == 0:
        with open(FILE_LAPORAN, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM_LAPORAN)
            writer.writeheader()


def baca_csv(nama_file):
    if not nama_file.exists() or nama_file.stat().st_size == 0:
        return []

    with open(nama_file, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def simpan_laporan(data):
    with open(FILE_LAPORAN, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_LAPORAN,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


def generate_id_laporan(data):
    nomor_terbesar = 0

    for laporan in data:
        id_laporan = laporan.get("id_laporan", "")

        if id_laporan.startswith("LF"):
            try:
                nomor = int(id_laporan[2:])
                nomor_terbesar = max(nomor_terbesar, nomor)
            except ValueError:
                continue

    return f"LF{nomor_terbesar + 1:03d}"


def cari_penghuni(id_penghuni):
    daftar_penghuni = baca_csv(FILE_PENGHUNI)

    for penghuni in daftar_penghuni:
        if penghuni.get("id_penghuni", "").strip() == str(id_penghuni).strip():
            return penghuni

    return None


def cari_kamar_penghuni(penghuni):
    data_kamar = baca_csv(FILE_KAMAR)

    id_properti = penghuni.get("id_properti", "").strip()
    nomor = penghuni.get("no_kamar", "").strip()

    for kamar in data_kamar:
        if (
            kamar.get("id_properti", "").strip() == id_properti
            and kamar.get("nomor_kamar", "").strip() == nomor
        ):
            return kamar

    return None


def tampilkan_fasilitas(data):
    print("\n" + "=" * 100)
    print(
        f"{'ID':<10}"
        f"{'Nama Fasilitas':<25}"
        f"{'Lokasi':<20}"
        f"{'Jumlah':<10}"
        f"{'Kondisi':<20}"
    )
    print("-" * 100)

    for fasilitas in data:
        print(
            f"{fasilitas.get('id_fasilitas', ''):<10}"
            f"{fasilitas.get('nama_fasilitas', ''):<25}"
            f"{fasilitas.get('lokasi', ''):<20}"
            f"{fasilitas.get('jumlah_unit', ''):<10}"
            f"{fasilitas.get('kondisi', ''):<20}"
        )

    print("=" * 100)


def pilih_fasilitas(data):
    while True:
        id_fasilitas = input(
            "\nMasukkan ID fasilitas yang rusak (0 untuk batal): "
        ).strip().upper()

        if id_fasilitas == "0":
            return None

        for fasilitas in data:
            if fasilitas.get("id_fasilitas", "").strip().upper() == id_fasilitas:
                return fasilitas

        print("[GAGAL] ID fasilitas tidak ditemukan. Silakan coba lagi.")


def kirim_laporan(id_penghuni):
    cek_akses("penghuni")
    siapkan_file()

    penghuni = cari_penghuni(id_penghuni)

    if not penghuni:
        print("[GAGAL] Data penghuni tidak ditemukan.")
        input("Tekan Enter untuk kembali...")
        return

    if penghuni.get("status", "").strip().lower() != "aktif":
        print("[GAGAL] Hanya penghuni aktif yang dapat membuat laporan.")
        input("Tekan Enter untuk kembali...")
        return

    id_properti = penghuni.get("id_properti", "").strip()

    if not id_properti:
        print("[GAGAL] Data properti penghuni belum tersedia.")
        input("Tekan Enter untuk kembali...")
        return

    kamar = cari_kamar_penghuni(penghuni)

    if not kamar:
        print("[GAGAL] Data kamar penghuni tidak ditemukan.")
        input("Tekan Enter untuk kembali...")
        return

    id_kamar = kamar.get("id_kamar", "").strip()

    semua_fasilitas = baca_csv(FILE_FASILITAS)

    fasilitas_kamar = [
        fasilitas for fasilitas in semua_fasilitas
        if fasilitas.get("id_properti", "").strip() == id_properti
        and fasilitas.get("id_kamar", "").strip() == id_kamar
        and fasilitas.get("status", "").strip().lower() == "aktif"
    ]

    if not fasilitas_kamar:
        print("[INFO] Belum ada fasilitas aktif di kamar ini.")
        input("Tekan Enter untuk kembali...")
        return

    print("\n========== DAFTAR FASILITAS KAMAR ==========")
    print(f"Properti : {id_properti}")
    print(f"Nomor Kamar : {kamar.get('nomor_kamar', '')}")

    tampilkan_fasilitas(fasilitas_kamar)

    fasilitas = pilih_fasilitas(fasilitas_kamar)

    if fasilitas is None:
        print("Pengiriman laporan dibatalkan.")
        return

    while True:
        deskripsi = input(
            "\nJelaskan kerusakan fasilitas: "
        ).strip()

        if deskripsi:
            break

        print("[GAGAL] Deskripsi tidak boleh kosong.")

    print("\n========== KONFIRMASI LAPORAN ==========")
    print(f"Nama Fasilitas : {fasilitas.get('nama_fasilitas', '')}")
    print(f"Nomor Kamar    : {kamar.get('nomor_kamar', '')}")
    print(f"Deskripsi      : {deskripsi}")

    while True:
        konfirmasi = input(
            "\nKirim laporan ini? (y/n): "
        ).strip().lower()

        if konfirmasi in ["y", "n"]:
            break

        print("[GAGAL] Masukkan y atau n.")

    if konfirmasi == "n":
        print("Pengiriman laporan dibatalkan.")
        return

    try:
        data_laporan = baca_csv(FILE_LAPORAN)

        laporan_baru = {
            "id_laporan": generate_id_laporan(data_laporan),
            "id_fasilitas": fasilitas.get("id_fasilitas", ""),
            "id_penghuni": str(id_penghuni),
            "tanggal_laporan": datetime.now().strftime("%Y-%m-%d"),
            "deskripsi": deskripsi,
            "status": "Menunggu Konfirmasi",
            "catatan_admin": ""
        }

        data_laporan.append(laporan_baru)
        simpan_laporan(data_laporan)

        print("\n[SUKSES] Laporan kerusakan berhasil dikirim.")
        print(f"ID Laporan: {laporan_baru['id_laporan']}")
        print("Silakan tunggu konfirmasi dari admin.")

    except (OSError, csv.Error) as error:
        print(f"\n[GAGAL] Laporan tidak dapat disimpan: {error}")

    input("\nTekan Enter untuk kembali...")


def menu_laporan_penghuni(id_penghuni):
    while True:
        print("\n========== LAPORAN KERUSAKAN FASILITAS ==========")
        print("1. Kirim Laporan Kerusakan")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            kirim_laporan(id_penghuni)

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid.")


if __name__ == "__main__":
    print("File ini harus dipanggil melalui dashboard penghuni.")
