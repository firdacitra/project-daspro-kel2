
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

from PengumumanPenghuni.helper import pengumuman_dipublikasikan


def tampilkan_daftar_pengumuman():
    data = pengumuman_dipublikasikan()

    print("\n" + "=" * 75)
    print("                    DAFTAR PENGUMUMAN KOS")
    print("=" * 75)

    if not data:
        print("Belum ada pengumuman yang dipublikasikan.")
        return []

    print(f"{'NO':<5} {'ID':<12} {'JUDUL':<38} {'TANGGAL':<15}")
    print("-" * 75)

    for nomor, item in enumerate(data, start=1):
        print(
            f"{nomor:<5} "
            f"{item.get('id_pengumuman', '-'):<12} "
            f"{item.get('judul', '-')[:36]:<38} "
            f"{item.get('tanggal_dibuat', '-'):<15}"
        )

    print("=" * 75)
    return data


def tampilkan_detail_pengumuman(data, nomor):
    if nomor < 1 or nomor > len(data):
        print("[INFO] Nomor pengumuman tidak valid.")
        return

    item = data[nomor - 1]

    print("\n" + "=" * 65)
    print("                    DETAIL PENGUMUMAN")
    print("=" * 65)
    print("Judul   :", item.get("judul", "-"))
    print("Tanggal :", item.get("tanggal_dibuat", "-"))
    print("-" * 65)
    print(item.get("isi", "-"))
    print("=" * 65)


def menu_pengumuman_penghuni():
    cek_akses("penghuni")
    while True:
        data = tampilkan_daftar_pengumuman()

        print("\n0. Kembali")

        if data:
            print("Masukkan nomor pengumuman untuk melihat detail.")

        pilihan = input("Pilihan: ").strip()

        if pilihan == "0":
            break

        if not data:
            print("[INFO] Belum ada pengumuman untuk ditampilkan.")
            continue

        if not pilihan.isdigit():
            print("[INFO] Masukkan nomor yang benar.")
            continue

        tampilkan_detail_pengumuman(data, int(pilihan))
        input("\nTekan Enter untuk kembali...")
