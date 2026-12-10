
import csv
import os

from helper import (
    baca_pembayaran,
    simpan_pembayaran,
    generate_id
)

FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE_PENGHUNI = os.path.join(
    os.path.dirname(FOLDER),
    "DataPenghuni",
    "data_penghuni.csv"
)

FILE_KAMAR = os.path.join(
    os.path.dirname(FOLDER),
    "DataKamar",
    "kamar.csv"
)


def baca_data_penghuni():
    if not os.path.exists(FILE_PENGHUNI):
        print("File data penghuni tidak ditemukan!")
        return []

    with open(FILE_PENGHUNI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def baca_data_kamar():
    if not os.path.exists(FILE_KAMAR):
        print("File data kamar tidak ditemukan!")
        return []

    with open(FILE_KAMAR, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def tampilkan_penghuni_aktif(data):
    print("\n" + "=" * 85)
    print("                         DATA PENGHUNI AKTIF")
    print("=" * 85)

    if not data:
        print("Belum ada penghuni aktif.")
        print("=" * 85)
        return

    print(
        f"{'ID PENGHUNI':<15}"
        f"{'NAMA':<25}"
        f"{'NO HP':<18}"
        f"{'NO KAMAR':<15}"
        f"{'STATUS':<12}"
    )
    print("-" * 85)

    for penghuni in data:
        print(
            f"{penghuni['id_penghuni']:<15}"
            f"{penghuni['nama'][:23]:<25}"
            f"{penghuni['no_hp']:<18}"
            f"{penghuni['no_kamar']:<15}"
            f"{penghuni['status']:<12}"
        )

    print("=" * 85)


def tambah_pembayaran():
    while True:
        print("\n========== TAMBAH TAGIHAN SEWA KOS ==========")

        data_penghuni = baca_data_penghuni()

        penghuni_aktif = [
            p for p in data_penghuni
            if p["status"].strip().lower() == "aktif"
        ]

        if not penghuni_aktif:
            print("Belum ada data penghuni aktif.")
            return

        tampilkan_penghuni_aktif(penghuni_aktif)

        # Memilih penghuni berdasarkan ID atau nama
        while True:
            cari = input(
                "\nMasukkan ID atau Nama Penghuni: "
            ).strip()

            if not cari:
                print("ID atau nama penghuni tidak boleh kosong!")
                continue

            hasil_cari = [
                p for p in penghuni_aktif
                if (
                    cari.lower() == p["id_penghuni"].strip().lower()
                    or cari.lower() in p["nama"].strip().lower()
                )
            ]

            if not hasil_cari:
                print("Penghuni tidak ditemukan!")
                continue

            if len(hasil_cari) == 1:
                penghuni_dipilih = hasil_cari[0]
                break

            print("\nDitemukan beberapa penghuni:")
            tampilkan_penghuni_aktif(hasil_cari)

            id_pilihan = input(
                "\nMasukkan ID Penghuni yang dimaksud: "
            ).strip().upper()

            penghuni_dipilih = next(
                (
                    p for p in hasil_cari
                    if p["id_penghuni"].strip().upper() == id_pilihan
                ),
                None
            )

            if penghuni_dipilih:
                break

            print("ID penghuni tidak sesuai dengan hasil pencarian!")

        id_penghuni = penghuni_dipilih["id_penghuni"]

        print("\nData Penghuni Terpilih")
        print(f"ID Penghuni : {id_penghuni}")
        print(f"Nama        : {penghuni_dipilih['nama']}")
        print(f"No. Kamar   : {penghuni_dipilih['no_kamar']}")

        # Mengambil harga kamar
        data_kamar = baca_data_kamar()

        if not data_kamar:
            print("Data kamar belum tersedia atau file kamar kosong!")
            return

        kamar_dipilih = next(
            (
                k for k in data_kamar
                if k["nomor_kamar"].strip().lower()
                == penghuni_dipilih["no_kamar"].strip().lower()
            ),
            None
        )

        if not kamar_dipilih:
            print("Data kamar penghuni tidak ditemukan!")
            return

        # Mengambil nominal sewa
        harga_sewa = kamar_dipilih["harga_sewa"].strip()

        try:
            jumlah_bayar = int(
                harga_sewa.replace("Rp", "")
                .replace(".", "")
                .replace(",", "")
                .replace(" ", "")
            )

            if jumlah_bayar <= 0:
                print("Harga sewa kamar tidak valid!")
                return

        except ValueError:
            print("Format harga sewa kamar tidak valid!")
            return

        print("\nInformasi Tagihan")
        print(f"Nomor Kamar : {kamar_dipilih['nomor_kamar']}")
        print(
            f"Harga Sewa  : Rp{jumlah_bayar:,}".replace(",", ".")
        )

        # Memasukkan periode pembayaran
        while True:
            bulan = input(
                "\nPeriode tagihan (contoh: Desember 2026): "
            ).strip()

            if bulan:
                break

            print("Periode tagihan tidak boleh kosong!")

        # Memeriksa tagihan ganda
        data_pembayaran = baca_pembayaran()

        tagihan_sama = any(
            p["id_penghuni"].strip().upper() == id_penghuni.strip().upper()
            and p["bulan"].strip().lower() == bulan.lower()
            for p in data_pembayaran
        )

        if tagihan_sama:
            print(
                "\nTagihan sewa kos untuk periode tersebut "
                "sudah terdaftar!"
            )

            lanjut = input(
                "\nTambah tagihan lain? (y/n): "
            ).strip().lower()

            if lanjut != "y":
                break

            continue

        # Membuat data pembayaran
        pembayaran_baru = {
            "id_pembayaran": generate_id(),
            "id_penghuni": id_penghuni,
            "nama_penghuni": penghuni_dipilih["nama"],
            "no_kamar": penghuni_dipilih["no_kamar"],
            "jumlah_bayar": str(jumlah_bayar),
            "bulan": bulan,
            "tanggal_bayar": "",
            "metode_pembayaran": "",
            "status": "Belum Lunas"
        }

        # Konfirmasi data
        print("\n========== KONFIRMASI TAGIHAN ==========")
        print(f"ID Pembayaran : {pembayaran_baru['id_pembayaran']}")
        print(f"Nama Penghuni : {pembayaran_baru['nama_penghuni']}")
        print(f"No. Kamar     : {pembayaran_baru['no_kamar']}")
        print(
            f"Jumlah Tagihan: Rp{jumlah_bayar:,}".replace(",", ".")
        )
        print(f"Periode       : {bulan}")
        print(f"Status        : {pembayaran_baru['status']}")
        print("========================================")

        konfirmasi = input(
            "Simpan tagihan? (y/n): "
        ).strip().lower()

        if konfirmasi == "y":
            data_pembayaran.append(pembayaran_baru)
            simpan_pembayaran(data_pembayaran)
            print("\nTagihan berhasil ditambahkan!")
        else:
            print("\nPenambahan tagihan dibatalkan.")

        lanjut = input(
            "\nTambah tagihan lainnya? (y/n): "
        ).strip().lower()

        if lanjut != "y":
            break


if __name__ == "__main__":
    tambah_pembayaran()
