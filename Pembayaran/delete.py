from helper import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel_pembayaran


def hapus_pembayaran():
    while True:
        data = baca_pembayaran()

        print("\n========== HAPUS DATA PEMBAYARAN ==========")

        if not data:
            print("Belum ada data pembayaran.")
            return

        tampilkan_tabel_pembayaran(data)

        id_cari = input(
            "\nMasukkan ID Pembayaran yang ingin dihapus: "
        ).strip().upper()

        pembayaran = next(
            (
                p for p in data
                if p["id_pembayaran"].strip().upper() == id_cari
            ),
            None
        )

        if not pembayaran:
            print("ID pembayaran tidak ditemukan!")

            ulang = input(
                "\nIngin mencari data lain? (y/n): "
            ).strip().lower()

            if ulang == "y":
                continue
            break

        # Menampilkan detail pembayaran
        print("\n========== DETAIL PEMBAYARAN ==========")
        print(f"ID Pembayaran : {pembayaran['id_pembayaran']}")
        print(f"ID Penghuni   : {pembayaran['id_penghuni']}")
        print(f"Nama Penghuni : {pembayaran['nama_penghuni']}")
        print(f"No. Kamar     : {pembayaran['no_kamar']}")
        print(
            f"Jumlah Bayar  : Rp{int(pembayaran['jumlah_bayar']):,}"
            .replace(",", ".")
        )
        print(f"Periode       : {pembayaran['bulan']}")
        print(f"Metode        : {pembayaran['metode_pembayaran'] or '-'}")
        print(f"Tanggal Bayar : {pembayaran['tanggal_bayar'] or '-'}")
        print(f"Status        : {pembayaran['status']}")
        print("=======================================")

        print("\nPERINGATAN!")
        print("Data pembayaran yang dihapus tidak dapat dikembalikan.")

        konfirmasi = input(
            "\nYakin ingin menghapus data ini? (y/n): "
        ).strip().lower()

        if konfirmasi == "y":
            konfirmasi_akhir = input(
                "Konfirmasi sekali lagi? (y/n): "
            ).strip().lower()

            if konfirmasi_akhir == "y":
                data.remove(pembayaran)
                simpan_pembayaran(data)

                print("\nData pembayaran berhasil dihapus!")
            else:
                print("\nPenghapusan dibatalkan.")
        else:
            print("\nPenghapusan dibatalkan.")

        ulang = input(
            "\nHapus pembayaran lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            break


if __name__ == "__main__":
    hapus_pembayaran()
