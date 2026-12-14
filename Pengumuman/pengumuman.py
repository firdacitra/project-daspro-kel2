# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from Pengumuman.create import tambah_pengumuman
from Pengumuman.read import tampilkan_pengumuman, detail_pengumuman
from Pengumuman.update import ubah_pengumuman
from Pengumuman.delete import hapus_pengumuman


def menu_pengumuman():
    cek_akses("admin")
    while True:
        print("\n========================================")
        print("           MENU PENGUMUMAN")
        print("========================================")
        print("1. Tambah Pengumuman")
        print("2. Lihat Semua Pengumuman")
        print("3. Lihat Detail Pengumuman")
        print("4. Ubah Pengumuman")
        print("5. Hapus Pengumuman")
        print("0. Kembali")
        print("========================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_pengumuman()

        elif pilihan == "2":
            tampilkan_pengumuman()

        elif pilihan == "3":
            tampilkan_pengumuman()
            id_pengumuman = input(
                "\nMasukkan ID pengumuman (0 untuk kembali): "
            ).strip()

            if id_pengumuman != "0":
                detail_pengumuman(id_pengumuman)

        elif pilihan == "4":
            ubah_pengumuman()

        elif pilihan == "5":
            hapus_pengumuman()

        elif pilihan == "0":
            break

        else:
            print("[INFO] Pilihan tidak valid.")


if __name__ == "__main__":
    menu_pengumuman()
