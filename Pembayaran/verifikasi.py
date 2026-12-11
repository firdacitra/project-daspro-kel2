
from helper import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel_pembayaran


def verifikasi_pembayaran():
    while True:
        data = baca_pembayaran()

        print("\n" + "=" * 65)
        print("                 VERIFIKASI PEMBAYARAN")
        print("=" * 65)

        # Mengambil pembayaran yang menunggu verifikasi
        pembayaran_pending = [
            p for p in data
            if p["status"].strip().lower() == "menunggu verifikasi"
        ]

        if not pembayaran_pending:
            print("Tidak ada pembayaran yang menunggu verifikasi.")
            print("=" * 65)
            input("\nTekan Enter untuk kembali...")
            return

        print("\nDAFTAR PENGAJUAN PEMBAYARAN")
        tampilkan_tabel_pembayaran(pembayaran_pending)

        id_cari = input(
            "\nMasukkan ID Pembayaran yang ingin diverifikasi "
            "(0 untuk kembali): "
        ).strip()

        if id_cari == "0":
            return

        pembayaran = next(
            (
                p for p in pembayaran_pending
                if p["id_pembayaran"].strip().lower() == id_cari.lower()
            ),
            None
        )

        if pembayaran is None:
            print("ID pembayaran tidak ditemukan dalam daftar pengajuan!")
            input("\nTekan Enter untuk mencoba lagi...")
            continue

        print("\n========== DETAIL PENGAJUAN ==========")
        print(f"ID Pembayaran : {pembayaran['id_pembayaran']}")
        print(f"Nama Penghuni : {pembayaran['nama_penghuni']}")
        print(f"No. Kamar     : {pembayaran['no_kamar']}")
        print(f"Periode       : {pembayaran['bulan']}")
        print(f"Jumlah Bayar  : Rp{int(pembayaran['jumlah_bayar']):,}".replace(",", "."))
        print(f"Metode        : {pembayaran['metode_pembayaran']}")
        print(f"Tanggal Bayar : {pembayaran['tanggal_bayar']}")
        print(f"Status        : {pembayaran['status']}")
        print("======================================")

        print("\n1. Setujui Pembayaran")
        print("2. Tolak Pembayaran")
        print("0. Batal")

        pilihan = input("Pilih tindakan: ").strip()

        if pilihan == "1":
            konfirmasi = input(
                "\nYakin ingin menyetujui pembayaran ini? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                pembayaran["status"] = "Lunas"
                simpan_pembayaran(data)
                print("\nPembayaran berhasil disetujui!")
                print("Status pembayaran sekarang: Lunas")

            elif konfirmasi == "n":
                print("\nPersetujuan dibatalkan.")
            else:
                print("\nPilihan tidak valid. Tidak ada perubahan.")

        elif pilihan == "2":
            konfirmasi = input(
                "\nYakin ingin menolak pembayaran ini? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                pembayaran["status"] = "Belum Lunas"
                pembayaran["metode_pembayaran"] = ""
                pembayaran["tanggal_bayar"] = ""

                simpan_pembayaran(data)
                print("\nPengajuan pembayaran berhasil ditolak.")
                print("Penghuni dapat mengajukan pembayaran kembali.")

            elif konfirmasi == "n":
                print("\nPenolakan dibatalkan.")
            else:
                print("\nPilihan tidak valid. Tidak ada perubahan.")

        elif pilihan == "0":
            continue

        else:
            print("\nPilihan tidak valid!")

        ulang = input(
            "\nVerifikasi pembayaran lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            return


if __name__ == "__main__":
    verifikasi_pembayaran()
