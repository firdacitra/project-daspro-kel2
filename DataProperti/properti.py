
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from create import tambah_properti
from read import tampilkan_properti
from update import ubah_properti
from delete import hapus_properti


def menu_properti():
    cek_akses("admin")
    while True:
        print("\n=====================================")
        print("          DATA PROPERTI KOS")
        print("=====================================")
        print("1. Tambah Properti")
        print("2. Lihat Semua Properti")
        print("3. Ubah Properti")
        print("4. Hapus Properti")
        print("0. Kembali ke Dashboard")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_properti()

        elif pilihan == "2":
            tampilkan_properti()

        elif pilihan == "3":
            ubah_properti()

        elif pilihan == "4":
            hapus_properti()

        elif pilihan == "0":
            print("\nKembali ke Dashboard...")
            return

        else:
            print("\n[ GAGAL ] Pilihan tidak valid!")
        
        input("\nTekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    menu_properti()
