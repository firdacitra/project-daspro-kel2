# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from create import tambah_kamar
from read import lihat_kamar
from update import ubah_kamar
from delete import hapus_kamar


def menu_kamar():
    cek_akses("admin")
    while True:
        print("\n==================== MENU DATA KAMAR ====================")
        print("1. Lihat kamar")
        print("2. Tambah kamar")
        print("3. Ubah kamar")
        print("4. Hapus kamar")
        print("0. Kembali ke dashboard")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            lihat_kamar()
        elif pilihan == "2":
            tambah_kamar()
        elif pilihan == "3":
            ubah_kamar()
        elif pilihan == "4":
            hapus_kamar()
        elif pilihan == "0":
            print("Kembali ke dashboard...")
            return
        else:
            print("[GAGAL] Pilihan tidak valid.")


if __name__ == "__main__":
    menu_kamar()