
# DASHBOARD PENGHUNI

# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses, clear_session

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

import os
import sys
from pathlib import Path

# Menentukan direktori utama project
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Memastikan folder utama dapat ditemukan saat program dijalankan
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from DashboardPenghuni.helper import cari_penghuni
from ProfilPenghuni.profil import menu_profil
from PembayaranPenghuni.menu_pembayaran import menu_pembayaran
from RiwayatPembayaran.riwayat import tampilkan_riwayat
from LaporanFasilitasPenghuni.laporan import menu_laporan_penghuni
from PengumumanPenghuni.pengumuman import menu_pengumuman_penghuni



def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_dashboard(penghuni):
    print("\n" + "=" * 50)
    print("             DASHBOARD PENGHUNI")
    print("=" * 50)

    print(f"Selamat Datang, {penghuni.get('nama') or '-'}!")
    print(f"ID Penghuni : {penghuni.get('id_penghuni') or '-'}")
    print(f"Nomor Kamar : {penghuni.get('no_kamar') or '-'}")

    print("=" * 50)


def konfirmasi_logout():
    while True:
        pilihan = input(
            "\nApakah Anda yakin ingin logout? (y/n): "
        ).strip().lower()

        if pilihan == "y":
            return True

        elif pilihan == "n":
            return False

        else:
            print("[GAGAL] Masukkan y atau n.")


def dashboard_penghuni(id_penghuni):
    cek_akses("penghuni")
    id_penghuni = str(id_penghuni).strip()

    while True:
        penghuni = cari_penghuni(id_penghuni)

        if penghuni is None:
            print("\nData penghuni tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
            return

        status = (penghuni.get("status") or "").strip().lower()

        if status != "aktif":
            print("\nAkun penghuni tidak aktif!")
            input("\nTekan Enter untuk kembali...")
            return

        bersihkan_layar()
        tampilkan_dashboard(penghuni)

        print("\nMENU UTAMA")
        print("-" * 50)
        print("1. Profil Saya")
        print("2. Pembayaran")
        print("3. Riwayat Pembayaran")
        print("4. Laporan Kerusakan")
        print("5. Pengumuman Kos")
        print("0. Logout")
        print("-" * 50)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            menu_profil(id_penghuni)

        elif pilihan == "2":
            menu_pembayaran(id_penghuni)

        elif pilihan == "3":
            tampilkan_riwayat(id_penghuni)
        
        elif pilihan == "4":
            menu_laporan_penghuni(id_penghuni)
            
        elif pilihan == "5":
            menu_pengumuman_penghuni()

        elif pilihan == "0":
            if konfirmasi_logout():
                clear_session()
                print("\nBerhasil logout dari Teman Kos.")
                return

            print("\nLogout dibatalkan.")
            input("\nTekan Enter untuk kembali...")

        else:
            print("\n[GAGAL] Pilihan menu tidak valid.")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        dashboard_penghuni(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
