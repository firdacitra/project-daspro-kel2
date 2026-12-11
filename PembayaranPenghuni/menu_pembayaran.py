from datetime import datetime

from PembayaranPenghuni.helper import (
    baca_pembayaran,
    simpan_pembayaran,
    format_rupiah
)


def tampilkan_tagihan(id_penghuni):
    data = baca_pembayaran()

    tagihan_penghuni = []

    for pembayaran in data:
        if pembayaran["id_penghuni"].strip().lower() == id_penghuni.strip().lower():
            tagihan_penghuni.append(pembayaran)

    print("\n" + "=" * 85)
    print("                         DAFTAR TAGIHAN SEWA KOS")
    print("=" * 85)

    if not tagihan_penghuni:
        print("Belum ada tagihan untuk Anda.")
        print("=" * 85)
        return []

    print(
        f"{'No':<5}"
        f"{'ID Pembayaran':<18}"
        f"{'Periode':<20}"
        f"{'Jumlah':<20}"
        f"{'Status':<22}"
    )
    print("-" * 85)

    for nomor, pembayaran in enumerate(tagihan_penghuni, start=1):
        print(
            f"{nomor:<5}"
            f"{pembayaran['id_pembayaran']:<18}"
            f"{pembayaran['bulan']:<20}"
            f"{format_rupiah(pembayaran['jumlah_bayar']):<20}"
            f"{pembayaran['status']:<22}"
        )

    print("=" * 85)

    return tagihan_penghuni


def bayar_tagihan(id_penghuni):
    data = baca_pembayaran()

    tagihan_tersedia = []

    for pembayaran in data:
        if (
            pembayaran["id_penghuni"].strip().lower() == id_penghuni.strip().lower()
            and pembayaran["status"].strip().lower() == "belum lunas"
        ):
            tagihan_tersedia.append(pembayaran)

    if not tagihan_tersedia:
        print("\nTidak ada tagihan yang bisa dibayar.")
        return

    print("\n========== TAGIHAN YANG BELUM DIBAYAR ==========")

    print(
        f"{'No':<5}"
        f"{'ID Pembayaran':<18}"
        f"{'Periode':<20}"
        f"{'Jumlah':<20}"
    )
    print("-" * 65)

    for nomor, pembayaran in enumerate(tagihan_tersedia, start=1):
        print(
            f"{nomor:<5}"
            f"{pembayaran['id_pembayaran']:<18}"
            f"{pembayaran['bulan']:<20}"
            f"{format_rupiah(pembayaran['jumlah_bayar']):<20}"
        )

    print("-" * 65)

    id_cari = input("\nMasukkan ID pembayaran yang ingin dibayar: ").strip()

    pembayaran_dipilih = None

    for pembayaran in data:
        if (
            pembayaran["id_pembayaran"].strip().lower() == id_cari.lower()
            and pembayaran["id_penghuni"].strip().lower() == id_penghuni.strip().lower()
        ):
            pembayaran_dipilih = pembayaran
            break

    if pembayaran_dipilih is None:
        print("ID pembayaran tidak ditemukan!")
        return

    if pembayaran_dipilih["status"].strip().lower() != "belum lunas":
        print("Tagihan ini tidak dapat dibayar kembali.")
        return

    print("\n========== DETAIL PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran_dipilih['id_pembayaran']}")
    print(f"Periode       : {pembayaran_dipilih['bulan']}")
    print(f"Jumlah Bayar  : {format_rupiah(pembayaran_dipilih['jumlah_bayar'])}")

    print("\nPILIH METODE PEMBAYARAN")
    print("1. Transfer")
    print("2. Tunai")

    while True:
        pilihan = input("Pilih metode pembayaran: ").strip()

        if pilihan == "1":
            metode = "Transfer"
            break
        elif pilihan == "2":
            metode = "Tunai"
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1 atau 2.")

    print("\n========== KONFIRMASI PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran_dipilih['id_pembayaran']}")
    print(f"Metode        : {metode}")
    print(f"Jumlah        : {format_rupiah(pembayaran_dipilih['jumlah_bayar'])}")

    konfirmasi = input("\nAjukan pembayaran sekarang? (y/n): ").strip().lower()

    if konfirmasi == "y":
        pembayaran_dipilih["metode_pembayaran"] = metode
        pembayaran_dipilih["tanggal_bayar"] = datetime.now().strftime("%Y-%m-%d")
        pembayaran_dipilih["status"] = "Menunggu Verifikasi"

        if simpan_pembayaran(data):
            print("\nPengajuan pembayaran berhasil!")
            print("Status: Menunggu Verifikasi")
            print("Silakan tunggu konfirmasi dari pemilik kos.")

    elif konfirmasi == "n":
        print("\nPengajuan pembayaran dibatalkan.")

    else:
        print("\nPilihan tidak valid. Pengajuan dibatalkan.")


def menu_pembayaran(id_penghuni):
    while True:
        print("\n" + "=" * 45)
        print("             MENU PEMBAYARAN")
        print("=" * 45)
        print("1. Lihat Tagihan")
        print("2. Bayar Tagihan")
        print("0. Kembali")
        print("=" * 45)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_tagihan(id_penghuni)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "2":
            bayar_tagihan(id_penghuni)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "0":
            return

        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        menu_pembayaran(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
