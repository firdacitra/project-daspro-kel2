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


def ubah_pengumuman():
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

    print("\nKosongkan input jika tidak ingin mengubah data.")

    judul = input(f"Judul baru [{item['judul']}]: ").strip()
    if judul:
        item["judul"] = judul

    print("\nIsi saat ini:")
    print(item["isi"])
    print("\nMasukkan isi baru. Ketik SELESAI pada baris baru untuk mengakhiri.")
    print("Ketik LANGKAH untuk mempertahankan isi lama.")

    baris_baru = []
    while True:
        baris = input()
        if baris.upper() in ("SELESAI", "LANGKAH"):
            break
        baris_baru.append(baris)

    if baris == "SELESAI":
        isi_baru = "\n".join(baris_baru).strip()
        if isi_baru:
            item["isi"] = isi_baru

    print("\nStatus:")
    print("1. Draft")
    print("2. Dipublikasikan")
    print("3. Diarsipkan")

    pilihan = input("Pilih status baru (Enter untuk tetap): ").strip()

    status = {
        "1": "Draft",
        "2": "Dipublikasikan",
        "3": "Diarsipkan"
    }

    if pilihan in status:
        item["status"] = status[pilihan]
    elif pilihan:
        print("[INFO] Pilihan status tidak valid.")
        return

    if konfirmasi("Simpan perubahan?"):
        simpan_pengumuman(data)
        print("[BERHASIL] Pengumuman berhasil diperbarui.")
    else:
        print("Perubahan dibatalkan.")
