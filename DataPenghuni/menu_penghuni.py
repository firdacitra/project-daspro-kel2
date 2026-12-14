
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from create import tambah_penghuni
from read import tampilkan_penghuni
from update import ubah_penghuni
from delete import hapus_penghuni


def menu_penghuni():
    cek_akses("admin")
    while True:
        print("\n======================================")
        print("           DATA PENGHUNI KOS")
        print("======================================")
        print("1. Tambah Data Penghuni")
        print("2. Lihat Data Penghuni")
        print("3. Ubah Data Penghuni")
        print("4. Nonaktifkan Penghuni")
        print("0. Kembali ke Dashboard")
        print("======================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_penghuni()

        elif pilihan == "2":
            tampilkan_penghuni()

        elif pilihan == "3":
            ubah_penghuni()

        elif pilihan == "4":
            hapus_penghuni()

        elif pilihan == "0":
            print("Kembali ke Dashboard...")
            return

        else:
            print("[GAGAL] Pilihan tidak valid.")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    menu_penghuni()
