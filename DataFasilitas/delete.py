
import csv
from pathlib import Path

FILE_CSV = Path(__file__).resolve().parent / "fasilitas.csv"

FIELDNAMES = [
    "id_fasilitas",
    "id_properti",
    "nama_fasilitas",
    "lokasi",
    "jumlah_unit",
    "kondisi",
    "status"
]


def tampilkan_tabel_fasilitas(data):
    judul = [
        "ID Fasilitas",
        "ID Properti",
        "Nama Fasilitas",
        "Lokasi",
        "Jumlah Unit",
        "Kondisi",
        "Status"
    ]

    baris = []

    for fasilitas in data:
        baris.append([
            fasilitas["id_fasilitas"],
            fasilitas["id_properti"],
            fasilitas["nama_fasilitas"],
            fasilitas["lokasi"],
            fasilitas["jumlah_unit"],
            fasilitas["kondisi"],
            fasilitas["status"]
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


def hapus_fasilitas():
    while True:
        print("\n========== HAPUS DATA FASILITAS ==========")

        if not FILE_CSV.exists():
            print("Belum ada data fasilitas.")
            return

        with open(
            FILE_CSV, "r", newline="", encoding="utf-8-sig"
        ) as file:
            data = list(csv.DictReader(file))

        if not data:
            print("Belum ada data fasilitas.")
            return

        # Tampilkan tabel fasilitas
        tampilkan_tabel_fasilitas(data)

        # Cari berdasarkan ID atau nama
        cari = input(
            "\nMasukkan ID atau nama fasilitas (Enter untuk kembali): "
        ).strip()

        if not cari:
            print("Kembali ke menu fasilitas...")
            return

        hasil = [
            f for f in data
            if f["id_fasilitas"].lower() == cari.lower()
            or cari.lower() in f["nama_fasilitas"].lower()
        ]

        if not hasil:
            print("\nData fasilitas tidak ditemukan!")

        else:
            # Jika hasil pencarian lebih dari satu
            if len(hasil) > 1:
                print("\nDitemukan beberapa fasilitas:")
                tampilkan_tabel_fasilitas(hasil)

                id_fasilitas = input(
                    "\nMasukkan ID fasilitas yang ingin dihapus: "
                ).strip().upper()

                fasilitas = next(
                    (
                        f for f in hasil
                        if f["id_fasilitas"].upper() == id_fasilitas
                    ),
                    None
                )

                if fasilitas is None:
                    print("ID fasilitas tidak sesuai dengan hasil pencarian!")
                    continue

            else:
                fasilitas = hasil[0]

            # Tampilkan detail fasilitas
            print("\n========== DETAIL FASILITAS ==========")
            print(f"ID Fasilitas   : {fasilitas['id_fasilitas']}")
            print(f"ID Properti    : {fasilitas['id_properti']}")
            print(f"Nama Fasilitas : {fasilitas['nama_fasilitas']}")
            print(f"Lokasi         : {fasilitas['lokasi']}")
            print(f"Jumlah Unit    : {fasilitas['jumlah_unit']}")
            print(f"Kondisi        : {fasilitas['kondisi']}")
            print(f"Status         : {fasilitas['status']}")

            print("\nPERINGATAN: Data yang dihapus tidak dapat dikembalikan!")

            # Konfirmasi pertama
            while True:
                konfirmasi = input(
                    "\nApakah kamu yakin ingin menghapus fasilitas ini? (y/n): "
                ).strip().lower()

                if konfirmasi in ["y", "n"]:
                    break

                print("Pilihan tidak valid! Masukkan y atau n.")

            if konfirmasi == "y":
                # Konfirmasi kedua
                while True:
                    konfirmasi_ulang = input(
                        "Konfirmasi sekali lagi? (y/n): "
                    ).strip().lower()

                    if konfirmasi_ulang in ["y", "n"]:
                        break

                    print("Pilihan tidak valid! Masukkan y atau n.")

                if konfirmasi_ulang == "y":
                    data.remove(fasilitas)

                    with open(
                        FILE_CSV, "w", newline="", encoding="utf-8"
                    ) as file:
                        writer = csv.DictWriter(
                            file,
                            fieldnames=FIELDNAMES
                        )
                        writer.writeheader()
                        writer.writerows(data)

                    print("\nData fasilitas berhasil dihapus!")

                else:
                    print("\nPenghapusan dibatalkan.")

            else:
                print("\nPenghapusan dibatalkan.")

        # Perulangan hapus fasilitas
        while True:
            ulang = input(
                "\nApakah ingin menghapus fasilitas lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu fasilitas...")
            break


if __name__ == "__main__":
    hapus_fasilitas()
