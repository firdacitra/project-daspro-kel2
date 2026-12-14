# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from create import tambah_pembayaran
from read import lihat_pembayaran
from update import ubah_pembayaran
from delete import hapus_pembayaran
from verifikasi import verifikasi_pembayaran


def menu_pembayaran():
    cek_akses("admin")
    while True:
        print("\n================================")
        print("        MENU PEMBAYARAN")
        print("================================")
        print("1. Tambah Pembayaran")
        print("2. Lihat Data Pembayaran")
        print("3. Ubah Pembayaran")
        print("4. Hapus Pembayaran")
        print("5. Verifikasi Pembayaran")
        print("0. Kembali ke Dashboard")
        print("================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_pembayaran()

        elif pilihan == "2":
            lihat_pembayaran()

        elif pilihan == "3":
            ubah_pembayaran()

        elif pilihan == "4":
            hapus_pembayaran()

        elif pilihan == "5":
            verifikasi_pembayaran()

        elif pilihan == "0":
            print("Kembali ke Dashboard...")
            break

        else:
            print("Pilihan tidak valid!")

        input("\nTekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    menu_pembayaran()