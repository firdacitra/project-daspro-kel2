
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"


def tampilkan_properti():
    print("\n========== DAFTAR PROPERTI ==========")

    if not FILE_CSV.exists() or FILE_CSV.stat().st_size == 0:
        print("Belum ada data properti.")
        return

    with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    if not data:
        print("Belum ada data properti.")
        return

    judul = [
        "ID Properti",
        "Nama Kos",
        "Alamat",
        "Telepon Pemilik",
        "Jumlah Lantai",
        "Deskripsi"
    ]

    baris = []

    for properti in data:
        baris.append([
            (properti.get("id_properti") or ""),
            (properti.get("nama_kos") or ""),
            (properti.get("alamat") or ""),
            (properti.get("telepon_pemilik") or ""),
            (properti.get("jumlah_lantai") or ""),
            (properti.get("deskripsi") or "")
        ])

    lebar = [len(teks) for teks in judul]

    for isi_baris in baris:
        for i in range(len(judul)):
            lebar[i] = max(lebar[i], len(str(isi_baris[i])))

    print()
    print(" | ".join(
        judul[i].ljust(lebar[i])
        for i in range(len(judul))
    ))

    print("-+-".join("-" * lebar[i] for i in range(len(judul))))

    for isi_baris in baris:
        print(" | ".join(
            str(isi_baris[i]).ljust(lebar[i])
            for i in range(len(judul))
        ))

    print("\n" + "-" * 50)
    print(f"Total properti: {len(data)}")


if __name__ == "__main__":
    tampilkan_properti()
