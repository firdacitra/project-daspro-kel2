# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses, clear_session

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

import csv
import os
import subprocess
import sys
from pathlib import Path
from Pengumuman.pengumuman import menu_pengumuman

# Lokasi folder utama project
PROJECT_DIR = Path(__file__).resolve().parent.parent


# Lokasi file CSV
FILE_PENGHUNI = PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"
FILE_KAMAR = PROJECT_DIR / "DataKamar" / "kamar.csv"
FILE_PROPERTI = PROJECT_DIR / "DataProperti" / "properti.csv"
FILE_FASILITAS = PROJECT_DIR / "DataFasilitas" / "fasilitas.csv"
FILE_PEMBAYARAN = PROJECT_DIR / "Pembayaran" / "pembayaran.csv"


# Menghitung jumlah data dalam CSV
def hitung_data(file_path):
    if not file_path.exists():
        return 0

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            return sum(1 for _ in csv.DictReader(file))
    except (OSError, csv.Error):
        return 0


# Membersihkan layar
def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


# Menampilkan ringkasan dashboard
def tampilkan_ringkasan():
    total_penghuni = hitung_data(FILE_PENGHUNI)
    total_kamar = hitung_data(FILE_KAMAR)
    total_properti = hitung_data(FILE_PROPERTI)
    total_fasilitas = hitung_data(FILE_FASILITAS)
    total_pembayaran = hitung_data(FILE_PEMBAYARAN)

    print("\n" + "=" * 55)
    print("                 DASHBOARD TEMAN KOS")
    print("=" * 55)

    print(f"{'Total Penghuni':<25}: {total_penghuni}")
    print(f"{'Total Kamar':<25}: {total_kamar}")
    print(f"{'Total Properti':<25}: {total_properti}")
    print(f"{'Total Fasilitas':<25}: {total_fasilitas}")
    print(f"{'Total Pembayaran':<25}: {total_pembayaran}")

    print("=" * 55)


# Menjalankan menu dari folder lain
def jalankan_modul(nama_folder, nama_file):
    folder = PROJECT_DIR / nama_folder
    file_program = folder / nama_file

    if not file_program.exists():
        print(f"File {nama_file} tidak ditemukan di folder {nama_folder}!")
        input("\nTekan Enter untuk kembali...")
        return

    try:
        subprocess.run(
            [sys.executable, str(file_program)],
            cwd=str(folder),
            check=False
        )
    except Exception as error:
        print(f"Terjadi kesalahan: {error}")
        input("\nTekan Enter untuk kembali...")


# Menu utama dashboard
# Menu utama dashboard
def dashboard():
    cek_akses("admin")
    while True:
        bersihkan_layar()
        tampilkan_ringkasan()

        print("\nMENU UTAMA")
        print("-" * 55)
        print("1. Data Penghuni")
        print("2. Data Kamar")
        print("3. Data Properti")
        print("4. Fasilitas Kos")
        print("5. Pembayaran")
        print("6. Pengumuman")
        print("0. Logout")
        print("-" * 55)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            jalankan_modul("DataPenghuni", "menu_penghuni.py")

        elif pilihan == "2":
            jalankan_modul("DataKamar", "menu_kamar.py")

        elif pilihan == "3":
            jalankan_modul("DataProperti", "properti.py")

        elif pilihan == "4":
            jalankan_modul("DataFasilitas", "fasilitas.py")

        elif pilihan == "5":
            jalankan_modul("Pembayaran", "pembayaran.py")
            
        elif pilihan == "6":
            menu_pengumuman()

        elif pilihan == "0":
            print("\n================================")
            print("         KONFIRMASI LOGOUT")
            print("================================")
            konfirmasi = input(
                "Apakah Anda yakin ingin logout? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                clear_session()
                print("\nBerhasil logout dari Teman Kos.")
                return

            elif konfirmasi == "n":
                print("\nLogout dibatalkan.")

            else:
                print("\nPilihan tidak valid. Logout dibatalkan.")

            input("\nTekan Enter untuk kembali...")

        else:
            print("\nPilihan tidak valid!")
            input("Tekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    dashboard()