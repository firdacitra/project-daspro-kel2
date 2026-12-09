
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


def ubah_properti():
    while True:
        print("\n========== UBAH DATA PROPERTI ==========")

        if not FILE_CSV.exists():
            print("Belum ada data properti.")
            return

        with open(FILE_CSV, "r", newline="", encoding="utf-8-sig") as file:
            data = list(csv.DictReader(file))

        if not data:
            print("Belum ada data properti.")
            return

        # Tampilkan tabel sebelum pencarian
        tampilkan_tabel(data)

        # Cari berdasarkan ID atau nama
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
            # Jika ditemukan beberapa properti
            if len(hasil) > 1:
                print("\nDitemukan beberapa properti:")
                tampilkan_tabel(hasil)

                id_properti = input(
                    "\nMasukkan ID properti yang ingin diubah: "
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

            print("\n========== DATA PROPERTI DIPILIH ==========")
            print(f"ID Properti : {properti['id_properti']}")
            print(f"Nama Kos    : {properti['nama_kos']}")

            print("\nTekan ENTER jika tidak ingin mengubah data.")

            nama = input(
                f"Nama kos [{properti['nama_kos']}]: "
            ).strip()

            alamat = input(
                f"Alamat [{properti['alamat']}]: "
            ).strip()

            telepon = input(
                f"Telepon pemilik [{properti['telepon_pemilik']}]: "
            ).strip()

            while True:
                lantai = input(
                    f"Jumlah lantai [{properti['jumlah_lantai']}]: "
                ).strip()

                if not lantai:
                    break

                if lantai.isdigit() and int(lantai) > 0:
                    break

                print("Jumlah lantai harus berupa angka lebih dari 0!")

            deskripsi = input(
                f"Deskripsi [{properti['deskripsi']}]: "
            ).strip()

            # Cek perubahan
            perubahan = {}

            if nama:
                perubahan["nama_kos"] = nama

            if alamat:
                perubahan["alamat"] = alamat

            if telepon:
                perubahan["telepon_pemilik"] = telepon

            if lantai:
                perubahan["jumlah_lantai"] = lantai

            if deskripsi:
                perubahan["deskripsi"] = deskripsi

            if not perubahan:
                print("\nTidak ada data yang diubah!")

            else:
                print("\n========== KONFIRMASI PERUBAHAN ==========")

                for kolom, nilai_baru in perubahan.items():
                    print(
                        f"{kolom.replace('_', ' ').title()} : "
                        f"{properti[kolom]} -> {nilai_baru}"
                    )

                # Konfirmasi sebelum menyimpan
                while True:
                    konfirmasi = input(
                        "\nSimpan perubahan? (y/n): "
                    ).strip().lower()

                    if konfirmasi in ["y", "n"]:
                        break

                    print("Pilihan tidak valid! Masukkan y atau n.")

                if konfirmasi == "y":
                    properti.update(perubahan)

                    with open(
                        FILE_CSV, "w", newline="", encoding="utf-8"
                    ) as file:
                        writer = csv.DictWriter(
                            file,
                            fieldnames=FIELDNAMES
                        )
                        writer.writeheader()
                        writer.writerows(data)

                    print("\nData properti berhasil diperbarui!")

                else:
                    print("\nPerubahan dibatalkan.")

        # Tanya apakah ingin mengubah properti lain
        while True:
            ulang = input(
                "\nApakah ingin mengubah properti lain? (y/n): "
            ).strip().lower()

            if ulang in ["y", "n"]:
                break

            print("Pilihan tidak valid! Masukkan y atau n.")

        if ulang == "n":
            print("\nKembali ke menu properti...")
            break


if __name__ == "__main__":
    ubah_properti()
