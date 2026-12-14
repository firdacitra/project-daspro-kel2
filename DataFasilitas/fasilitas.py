
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from create import tambah_fasilitas
from read import tampilkan_fasilitas
from update import ubah_fasilitas
from delete import hapus_fasilitas
from admin_laporan import menu_laporan_admin


def menu_fasilitas():
    cek_akses("admin")
    while True:
        print("\n=====================================")
        print("           FASILITAS KOS")
        print("=====================================")
        print("1. Tambah Inventaris")
        print("2. Lihat Inventaris")
        print("3. Ubah Inventaris")
        print("4. Hapus Inventaris")
        print("5. Lihat Laporan Kerusakan")
        print("0. Kembali ke Dashboard")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_fasilitas()

        elif pilihan == "2":
            tampilkan_fasilitas()

        elif pilihan == "3":
            ubah_fasilitas()

        elif pilihan == "4":
            hapus_fasilitas()

        elif pilihan == "5":
            menu_laporan_admin()

        elif pilihan == "0":
            print("Kembali ke Dashboard...")
            return

        else:
            print("[GAGAL] Pilihan tidak valid!")
            input("Tekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    menu_fasilitas()
