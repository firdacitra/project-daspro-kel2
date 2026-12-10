#Dashboard Penghuni

import os

from DashboardPenghuni.helper import cari_penghuni

from ProfilPenghuni.profil import menu_profil
from PembayaranPenghuni.menu_pembayaran import menu_pembayaran
from RiwayatPembayaran.riwayat import tampilkan_riwayat


def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_dashboard(penghuni):
    print("\n" + "=" * 50)
    print("             DASHBOARD PENGHUNI")
    print("=" * 50)

    print(f"Selamat Datang, {penghuni['nama']}!")
    print(f"ID Penghuni : {penghuni['id_penghuni']}")
    print(f"Nomor Kamar : {penghuni['no_kamar']}")

    print("=" * 50)


def dashboard_penghuni(id_penghuni):
    while True:
        penghuni = cari_penghuni(id_penghuni)

        if penghuni is None:
            print("\nData penghuni tidak ditemukan!")
            return

        if penghuni["status"].strip().lower() != "aktif":
            print("\nAkun penghuni tidak aktif!")
            return

        bersihkan_layar()
        tampilkan_dashboard(penghuni)

        print("\nMENU UTAMA")
        print("-" * 50)
        print("1. Profil Saya")
        print("2. Pembayaran")
        print("3. Riwayat Pembayaran")
        print("0. Logout")
        print("-" * 50)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            menu_profil(id_penghuni)

        elif pilihan == "2":
            menu_pembayaran(id_penghuni)

        elif pilihan == "3":
            tampilkan_riwayat(id_penghuni)

        elif pilihan == "0":
            konfirmasi = input(
                "\nApakah Anda yakin ingin logout? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                print("\nBerhasil logout dari Teman Kos.")
                return

            elif konfirmasi == "n":
                print("\nLogout dibatalkan.")

            else:
                print("\nPilihan tidak valid.")

            input("\nTekan Enter untuk kembali...")

        else:
            print("\nPilihan tidak valid!")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        dashboard_penghuni(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")