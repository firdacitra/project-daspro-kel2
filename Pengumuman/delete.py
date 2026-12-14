# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from Pengumuman.helper import baca_pengumuman, simpan_pengumuman, konfirmasi
from Pengumuman.read import tampilkan_pengumuman


def hapus_pengumuman():
    tampilkan_pengumuman()

    data = baca_pengumuman()
    if not data:
        return

    id_pengumuman = input("\nMasukkan ID pengumuman (0 untuk kembali): ").strip()

    if id_pengumuman == "0":
        return

    item = next(
        (x for x in data
         if x.get("id_pengumuman", "").upper() == id_pengumuman.upper()),
        None
    )

    if item is None:
        print("[INFO] Pengumuman tidak ditemukan.")
        return

    print("\nJudul:", item.get("judul", "-"))

    if konfirmasi("Yakin ingin menghapus pengumuman ini?"):
        data.remove(item)
        simpan_pengumuman(data)
        print("[BERHASIL] Pengumuman berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")
