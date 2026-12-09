
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "properti.csv"

FIELDNAMES = [
    "id_properti",
    "nama_kos",
    "alamat",
    "telepon_pemilik",
    "jumlah_lantai",
    "deskripsi"
]


def tampilkan_tabel(data):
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


def hapus_properti():
    while True:
        print("\n========== HAPUS DATA PROPERTI ==========")

        if not FILE_CSV.exists():
            print("Belum ada data properti.")
            return

        with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
            data = list(csv.DictReader(file))

        if not data:
            print("Belum ada data properti.")
            return

        # Tampilkan seluruh data properti
        tampilkan_tabel(data)

        # Pencarian berdasarkan ID atau nama
        cari = input(
            "\nMasukkan ID atau nama kos (Enter untuk kembali): "
        ).strip()

        if not cari:
            print("Kembali ke menu properti...")
            return

        hasil = [
            p for p in data
            if p["id_properti"].lower() == cari.lower()
            or cari.lower() in p["nama_kos"].lower()
        ]

        if not hasil:
            print("\nData properti tidak ditemukan!")

        else:
            # Jika hasil pencarian lebih dari satu
            if len(hasil) > 1:
                print("\nDitemukan beberapa properti:")
                tampilkan_tabel(hasil)

                id_properti = input(
                    "\nMasukkan ID properti yang ingin dihapus: "
                ).strip().upper()

                properti = next(
                    (
                        p for p in hasil
                        if p["id_properti"].upper() == id_properti
                    ),
                    None
                )

                if properti is None:
                    print("ID properti tidak sesuai dengan hasil pencarian!")
                    continue

            else:
                properti = hasil[0]

            # Tampilkan detail properti yang dipilih
            print("\n========== DETAIL PROPERTI ==========")
            print(f"ID Properti    : {properti['id_properti']}")
            print(f"Nama Kos       : {properti['nama_kos']}")
            print(f"Alamat         : {properti['alamat']}")
            print(f"Telepon Pemilik: {properti['telepon_pemilik']}")
            print(f"Jumlah Lantai  : {properti['jumlah_lantai']}")
            print(f"Deskripsi      : {properti['deskripsi']}")

            print("\nPERINGATAN: Data yang dihapus tidak dapat dikembalikan!")

            # Konfirmasi penghapusan
            while True:
                konfirmasi = input(
                    "\nApakah kamu yakin ingin menghapus properti ini? (y/n): "
                ).strip().lower()

                if konfirmasi in ["y", "n"]:
                    break

                print("Pilihan tidak valid! Masukkan y atau n.")

            if konfirmasi == "y":
                data.remove(properti)

                with open(
                    FILE_CSV, "w", newline="", encoding="utf-8"
                ) as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=FIELDNAMES
                    )
                    writer.writeheader()
                    writer.writerows(data)

                print("\nData properti berhasil dihapus!")

            else:
                print("\nPenghapusan dibatalkan.")

        # Perulangan hapus data
        while True:
            ulang = input(
                "\nApakah ingin menghapus properti lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu properti...")
            break


if __name__ == "__main__":
    hapus_properti()
