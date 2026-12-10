
from datetime import datetime

from helper import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel_pembayaran


def ubah_pembayaran():
    while True:
        data = baca_pembayaran()

        print("\n========== UBAH DATA PEMBAYARAN ==========")

        if not data:
            print("Belum ada data pembayaran.")
            return

        tampilkan_tabel_pembayaran(data)

        # Mencari pembayaran berdasarkan ID atau nama penghuni
        while True:
            cari = input(
                "\nMasukkan ID Pembayaran atau Nama Penghuni: "
            ).strip()

            if not cari:
                print("ID atau nama penghuni tidak boleh kosong!")
                continue

            hasil_cari = [
                p for p in data
                if (
                    cari.lower() == p["id_pembayaran"].strip().lower()
                    or cari.lower() in p["nama_penghuni"].strip().lower()
                )
            ]

            if not hasil_cari:
                print("Data pembayaran tidak ditemukan!")
                break

            if len(hasil_cari) == 1:
                pembayaran = hasil_cari[0]
                break

            print("\nDitemukan beberapa pembayaran:")
            tampilkan_tabel_pembayaran(hasil_cari)

            id_pilihan = input(
                "\nMasukkan ID Pembayaran yang ingin diubah: "
            ).strip().upper()

            pembayaran = next(
                (
                    p for p in hasil_cari
                    if p["id_pembayaran"].strip().upper() == id_pilihan
                ),
                None
            )

            if pembayaran:
                break

            print("ID pembayaran tidak sesuai dengan hasil pencarian!")
        else:
            break

        if not hasil_cari:
            ulang = input(
                "\nIngin mencari data lain? (y/n): "
            ).strip().lower()

            if ulang == "y":
                continue
            break

        perubahan = pembayaran.copy()

        print("\n========== DETAIL PEMBAYARAN ==========")
        print(f"ID Pembayaran : {pembayaran['id_pembayaran']}")
        print(f"Nama Penghuni : {pembayaran['nama_penghuni']}")
        print(f"No. Kamar     : {pembayaran['no_kamar']}")
        print(
            f"Jumlah Tagihan: Rp{int(pembayaran['jumlah_bayar']):,}"
            .replace(",", ".")
        )
        print(f"Periode       : {pembayaran['bulan']}")
        print(f"Metode        : {pembayaran['metode_pembayaran'] or '-'}")
        print(f"Tanggal Bayar : {pembayaran['tanggal_bayar'] or '-'}")
        print(f"Status        : {pembayaran['status']}")
        print("=======================================")

        print("\nKosongkan input jika tidak ingin mengubah data.")

        # Mengubah periode tagihan
        while True:
            bulan = input(
                f"\nPeriode tagihan [{pembayaran['bulan']}]: "
            ).strip()

            if not bulan:
                break

            perubahan["bulan"] = bulan
            break

        # Memeriksa tagihan ganda
        tagihan_sama = any(
            p["id_pembayaran"] != pembayaran["id_pembayaran"]
            and p["id_penghuni"].strip().upper()
                == pembayaran["id_penghuni"].strip().upper()
            and p["bulan"].strip().lower()
                == perubahan["bulan"].strip().lower()
            for p in data
        )

        if tagihan_sama:
            print(
                "\nTagihan untuk penghuni dan periode tersebut "
                "sudah terdaftar!"
            )
            continue

        # Mengubah status pembayaran
        print("\nStatus Pembayaran:")
        print("1. Belum Lunas")
        print("2. Menunggu Verifikasi")
        print("3. Lunas")

        status = {
            "1": "Belum Lunas",
            "2": "Menunggu Verifikasi",
            "3": "Lunas"
        }

        while True:
            pilihan_status = input(
                f"Pilih status [{pembayaran['status']}]: "
            ).strip()

            if not pilihan_status:
                status_baru = pembayaran["status"]
                break

            if pilihan_status in status:
                status_baru = status[pilihan_status]
                break

            print("Pilihan status tidak valid!")

        perubahan["status"] = status_baru

        # Jika belum lunas, metode dan tanggal dikosongkan
        if status_baru == "Belum Lunas":
            perubahan["metode_pembayaran"] = ""
            perubahan["tanggal_bayar"] = ""

        else:
            # Metode pembayaran
            if status_baru == "Menunggu Verifikasi":
                print("\nMetode Pembayaran: Transfer")
                metode_baru = "Transfer"

            else:
                print("\nMetode Pembayaran:")
                print("1. Transfer")
                print("2. Tunai")

                metode_lama = pembayaran["metode_pembayaran"]

                while True:
                    pilihan_metode = input(
                        f"Pilih metode [{metode_lama or '-'}]: "
                    ).strip()

                    if not pilihan_metode:
                        if metode_lama in ["Transfer", "Tunai"]:
                            metode_baru = metode_lama
                            break

                        print("Metode pembayaran harus dipilih!")
                        continue

                    if pilihan_metode == "1":
                        metode_baru = "Transfer"
                        break
                    elif pilihan_metode == "2":
                        metode_baru = "Tunai"
                        break
                    else:
                        print("Pilihan metode tidak valid!")

            perubahan["metode_pembayaran"] = metode_baru

            # Tanggal pembayaran
            while True:
                tanggal = input(
                    f"Tanggal bayar YYYY-MM-DD "
                    f"[{pembayaran['tanggal_bayar'] or '-'}]: "
                ).strip()

                if not tanggal:
                    tanggal = pembayaran["tanggal_bayar"]

                if not tanggal:
                    print("Tanggal pembayaran wajib diisi!")
                    continue

                try:
                    datetime.strptime(tanggal, "%Y-%m-%d")
                    perubahan["tanggal_bayar"] = tanggal
                    break
                except ValueError:
                    print("Format tanggal salah! Gunakan YYYY-MM-DD.")

        # Menampilkan perubahan
        print("\n========== KONFIRMASI PERUBAHAN ==========")
        print(f"ID Pembayaran : {perubahan['id_pembayaran']}")
        print(f"Nama Penghuni : {perubahan['nama_penghuni']}")
        print(f"No. Kamar     : {perubahan['no_kamar']}")
        print(
            f"Jumlah Tagihan: Rp{int(perubahan['jumlah_bayar']):,}"
            .replace(",", ".")
        )
        print(f"Periode       : {perubahan['bulan']}")
        print(f"Metode        : {perubahan['metode_pembayaran'] or '-'}")
        print(f"Tanggal Bayar : {perubahan['tanggal_bayar'] or '-'}")
        print(f"Status        : {perubahan['status']}")
        print("==========================================")

        konfirmasi = input(
            "Simpan perubahan? (y/n): "
        ).strip().lower()

        if konfirmasi == "y":
            pembayaran.update(perubahan)
            simpan_pembayaran(data)
            print("\nData pembayaran berhasil diperbarui!")
        else:
            print("\nPerubahan dibatalkan.")

        ulang = input(
            "\nUbah pembayaran lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            break


if __name__ == "__main__":
    ubah_pembayaran()
