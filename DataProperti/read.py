
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"


def tampilkan_properti():
    print("\n========== DAFTAR PROPERTI ==========")

    if not FILE_CSV.exists():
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
            properti["id_properti"],
            properti["nama_kos"],
            properti["alamat"],
            properti["telepon_pemilik"],
            properti["jumlah_lantai"],
            properti["deskripsi"]
        ])

    # Menentukan lebar kolom berdasarkan teks terpanjang
    lebar = [len(teks) for teks in judul]

    for isi_baris in baris:
        for i in range(len(judul)):
            lebar[i] = max(lebar[i], len(str(isi_baris[i])))

    # Menampilkan tabel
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
