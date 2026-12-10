
from RiwayatPembayaran.helper import cari_riwayat, format_rupiah


def tampilkan_riwayat(id_penghuni):
    while True:
        data = cari_riwayat(id_penghuni)

        print("\n" + "=" * 100)
        print("                         RIWAYAT PEMBAYARAN")
        print("=" * 100)

        if not data:
            print("Belum ada riwayat pembayaran.")
            print("=" * 100)
            input("\nTekan Enter untuk kembali...")
            return

        print(
            f"{'No':<5}"
            f"{'ID Pembayaran':<18}"
            f"{'Periode':<18}"
            f"{'Tanggal Bayar':<18}"
            f"{'Jumlah':<18}"
            f"{'Metode':<15}"
            f"{'Status':<20}"
        )

        print("-" * 100)

        for nomor, pembayaran in enumerate(data, start=1):
            print(
                f"{nomor:<5}"
                f"{pembayaran['id_pembayaran']:<18}"
                f"{pembayaran['bulan']:<18}"
                f"{pembayaran['tanggal_bayar'] or '-':<18}"
                f"{format_rupiah(pembayaran['jumlah_bayar']):<18}"
                f"{pembayaran['metode_pembayaran'] or '-':<15}"
                f"{pembayaran['status']:<20}"
            )

        print("=" * 100)

        print("\nMENU RIWAYAT")
        print("1. Cari Riwayat Pembayaran")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            cari_berdasarkan_id(id_penghuni)

        elif pilihan == "0":
            return

        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk mencoba lagi...")


def cari_berdasarkan_id(id_penghuni):
    data = cari_riwayat(id_penghuni)

    if not data:
        print("Belum ada riwayat pembayaran.")
        return

    id_cari = input("\nMasukkan ID pembayaran: ").strip()

    ditemukan = None

    for pembayaran in data:
        if pembayaran["id_pembayaran"].strip().lower() == id_cari.lower():
            ditemukan = pembayaran
            break

    if ditemukan is None:
        print("\nRiwayat pembayaran tidak ditemukan!")
        return

    print("\n========== DETAIL RIWAYAT PEMBAYARAN ==========")
    print(f"ID Pembayaran   : {ditemukan['id_pembayaran']}")
    print(f"ID Penghuni     : {ditemukan['id_penghuni']}")
    print(f"Nama Penghuni   : {ditemukan['nama_penghuni']}")
    print(f"Nomor Kamar     : {ditemukan['no_kamar']}")
    print(f"Periode         : {ditemukan['bulan']}")
    print(f"Tanggal Bayar   : {ditemukan['tanggal_bayar'] or '-'}")
    print(f"Jumlah Bayar    : {format_rupiah(ditemukan['jumlah_bayar'])}")
    print(f"Metode          : {ditemukan['metode_pembayaran'] or '-'}")
    print(f"Status          : {ditemukan['status']}")
    print("=" * 50)

    input("\nTekan Enter untuk kembali...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        tampilkan_riwayat(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
