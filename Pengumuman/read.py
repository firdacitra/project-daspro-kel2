# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from Pengumuman.helper import baca_pengumuman


def tampilkan_pengumuman():
    data = baca_pengumuman()

    print("\n" + "=" * 85)
    print("                         DAFTAR PENGUMUMAN")
    print("=" * 85)

    if not data:
        print("Belum ada pengumuman.")
        return

    print(f"{'ID':<12} {'JUDUL':<30} {'TANGGAL':<15} {'STATUS':<15}")
    print("-" * 85)

    for item in data:
        print(
            f"{item.get('id_pengumuman', '-'):<12} "
            f"{item.get('judul', '-')[:28]:<30} "
            f"{item.get('tanggal_dibuat', '-'):<15} "
            f"{item.get('status', '-'):<15}"
        )

    print("=" * 85)


def detail_pengumuman(id_pengumuman):
    data = baca_pengumuman()

    for item in data:
        if item.get("id_pengumuman", "").upper() == id_pengumuman.upper():
            print("\n" + "=" * 60)
            print("                 DETAIL PENGUMUMAN")
            print("=" * 60)
            print("ID       :", item.get("id_pengumuman", "-"))
            print("Judul    :", item.get("judul", "-"))
            print("Tanggal  :", item.get("tanggal_dibuat", "-"))
            print("Status   :", item.get("status", "-"))
            print("-" * 60)
            print(item.get("isi", "-"))
            print("=" * 60)
            return

    print("[INFO] Pengumuman tidak ditemukan.")
