
import time
import sys
from pathlib import Path
from getpass import getpass

# Mengambil lokasi folder utama project
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Menambahkan folder project dan Login ke pencarian modul
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from helper import baca_users, hash_password
from registrasi import registrasi_penghuni
from Dashboard.dashboard import dashboard
from DashboardPenghuni.DashboardPenghuni import dashboard_penghuni
from session import set_session, clear_session


BATAS_PERCOBAAN = 3
WAKTU_KUNCI = 300


def proses_login():
    percobaan = 0

    while True:
        data_users = baca_users()

        print("\n================================")
        print("          LOGIN TEMAN KOS")
        print("================================")
        username = input("Username (0 untuk kembali) : ").strip()
        if username == "0":
            return None

        password = getpass("Password (0 untuk kembali) : ")
        if password == "0":
            return None

        password_hash = hash_password(password)
        akun_ditemukan = None

        for akun in data_users:
            if akun["username"].lower() == username.lower():
                if (
                    akun["password"] == password
                    or akun["password"] == password_hash
                ):
                    akun_ditemukan = akun
                    break

        if akun_ditemukan:
            print("\nLogin berhasil!")
            print(f"Selamat datang, {username}!")
            return akun_ditemukan

        percobaan += 1
        sisa = BATAS_PERCOBAAN - percobaan

        print("\nUsername atau password salah!")

        if sisa > 0:
            print(f"Sisa percobaan: {sisa}")

        if percobaan >= BATAS_PERCOBAAN:
            print("\n================================")
            print("       AKUN SEMENTARA DIKUNCI")
            print("================================")
            print("Terlalu banyak percobaan login.")
            print("Silakan tunggu selama 5 menit.")

            waktu_tunggu = WAKTU_KUNCI

            while waktu_tunggu > 0:
                menit = waktu_tunggu // 60
                detik = waktu_tunggu % 60

                print(
                    f"Waktu tersisa: {menit:02d}:{detik:02d}",
                    end="\r"
                )

                time.sleep(1)
                waktu_tunggu -= 1

            print("\nWaktu penguncian selesai.")
            percobaan = 0


def menu_awal():
    while True:
        print("\n================================")
        print("           TEMAN KOS")
        print("================================")
        print("1. Login")
        print("2. Registrasi Penghuni")
        print("0. Keluar")
        print("================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            akun = proses_login()

            if akun is None:
                continue

            if akun["role"] == "admin":
                print("\nAnda masuk sebagai ADMIN.")
                set_session("admin", {"username": akun["username"], "id_penghuni": ""})
                dashboard()
                clear_session()

            elif akun["role"] == "penghuni":
                set_session("penghuni", {"username": akun["username"], "id_penghuni": akun["id_penghuni"]})
                dashboard_penghuni(akun["id_penghuni"])
                clear_session()

            else:
                print("Role akun tidak dikenali.")
                input("\nTekan Enter untuk kembali...")

        elif pilihan == "2":
            registrasi_penghuni()
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Teman Kos!")
            break

        else:
            print("\nPilihan tidak valid!")


if __name__ == "__main__":
    menu_awal()
