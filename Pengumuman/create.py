# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from Pengumuman.helper import (
    baca_pengumuman,
    simpan_pengumuman,
    generate_id,
    tanggal_sekarang,
    konfirmasi
)


def tambah_pengumuman():
    print("\n========================================")
    print("          TAMBAH PENGUMUMAN")
    print("========================================")

    judul = input("Judul pengumuman : ").strip()
    if not judul:
        print("[GAGAL] Judul tidak boleh kosong.")
        return

    print("Isi pengumuman (ketik SELESAI pada baris baru untuk mengakhiri):")
    isi_baris = []

    while True:
        baris = input()
        if baris.upper() == "SELESAI":
            break
        isi_baris.append(baris)

    isi = "\n".join(isi_baris).strip()

    if not isi:
        print("[GAGAL] Isi pengumuman tidak boleh kosong.")
        return

    if not konfirmasi("Simpan pengumuman ini?"):
        print("Penambahan dibatalkan.")
        return

    data = baca_pengumuman()

    data.append({
        "id_pengumuman": generate_id(),
        "judul": judul,
        "isi": isi,
        "tanggal_dibuat": tanggal_sekarang(),
        "status": "Draft"
    })

    simpan_pengumuman(data)
    print("[BERHASIL] Pengumuman berhasil ditambahkan.")
