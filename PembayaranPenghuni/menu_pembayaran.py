
# PEMBAYARAN PENGHUNI

# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

from datetime import datetime

from PembayaranPenghuni.helper import (
    baca_pembayaran,
    simpan_pembayaran,
    format_rupiah
)


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()

        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        else:
            print("[GAGAL] Masukkan y atau n.")


def tampilkan_tagihan(id_penghuni):
    data = baca_pembayaran()

    id_penghuni = str(id_penghuni).strip().lower()

    tagihan_penghuni = [
        p for p in data
        if p.get("id_penghuni", "").strip().lower() == id_penghuni
    ]

    print("\n" + "=" * 90)
    print("                         DAFTAR TAGIHAN SEWA KOS")
    print("=" * 90)

    if not tagihan_penghuni:
        print("Belum ada tagihan untuk Anda.")
        print("=" * 90)
        return []

    print(
        f"{'No':<5}"
        f"{'ID Pembayaran':<18}"
        f"{'Periode':<20}"
        f"{'Jumlah':<20}"
        f"{'Tanggal Bayar':<16}"
        f"{'Status':<22}"
    )

    print("-" * 90)

    for nomor, pembayaran in enumerate(tagihan_penghuni, start=1):
        print(
            f"{nomor:<5}"
            f"{pembayaran.get('id_pembayaran', '-'):<18}"
            f"{pembayaran.get('bulan', '-'):<20}"
            f"{format_rupiah(pembayaran.get('jumlah_bayar', '')):<20}"
            f"{pembayaran.get('tanggal_bayar') or '-':<16}"
            f"{pembayaran.get('status', '-'):<22}"
        )

    print("=" * 90)
    print(f"Total tagihan: {len(tagihan_penghuni)}")

    return tagihan_penghuni


def tampilkan_tagihan_belum_lunas(data):
    print("\n========== TAGIHAN YANG BELUM DIBAYAR ==========")

    print(
        f"{'No':<5}"
        f"{'ID Pembayaran':<18}"
        f"{'Periode':<20}"
        f"{'Jumlah':<20}"
    )

    print("-" * 65)

    for nomor, pembayaran in enumerate(data, start=1):
        print(
            f"{nomor:<5}"
            f"{pembayaran.get('id_pembayaran', '-'):<18}"
            f"{pembayaran.get('bulan', '-'):<20}"
            f"{format_rupiah(pembayaran.get('jumlah_bayar', '')):<20}"
        )

    print("-" * 65)


def bayar_tagihan(id_penghuni):
    data = baca_pembayaran()

    id_penghuni = str(id_penghuni).strip().lower()

    tagihan_tersedia = [
        p for p in data
        if (
            p.get("id_penghuni", "").strip().lower() == id_penghuni
            and p.get("status", "").strip().lower() == "belum lunas"
        )
    ]

    if not tagihan_tersedia:
        print("\nTidak ada tagihan yang bisa dibayar.")
        return

    tampilkan_tagihan_belum_lunas(tagihan_tersedia)

    while True:
        id_cari = input(
            "\nMasukkan ID pembayaran yang ingin dibayar "
            "(0 untuk kembali): "
        ).strip().upper()

        if id_cari == "0":
            print("Kembali ke menu pembayaran...")
            return

        if not id_cari:
            print("[GAGAL] ID pembayaran tidak boleh kosong.")
            continue

        pembayaran_dipilih = next(
            (
                p for p in tagihan_tersedia
                if p.get("id_pembayaran", "").strip().upper() == id_cari
            ),
            None
        )

        if pembayaran_dipilih is None:
            print("[GAGAL] ID pembayaran tidak ditemukan dalam tagihan Anda.")
            continue

        break

    print("\n========== DETAIL PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran_dipilih.get('id_pembayaran', '-')}")
    print(f"Periode       : {pembayaran_dipilih.get('bulan', '-')}")
    print(
        f"Jumlah Bayar  : "
        f"{format_rupiah(pembayaran_dipilih.get('jumlah_bayar', ''))}"
    )
    print(f"Status        : {pembayaran_dipilih.get('status', '-')}")
    print("=======================================")

    print("\nPILIH METODE PEMBAYARAN")
    print("1. Transfer")
    print("2. Tunai")
    print("0. Kembali")

    while True:
        pilihan = input("Pilih metode pembayaran: ").strip()

        if pilihan == "1":
            metode = "Transfer"
            break

        elif pilihan == "2":
            metode = "Tunai"
            break

        elif pilihan == "0":
            print("Pengajuan pembayaran dibatalkan.")
            return

        else:
            print("[GAGAL] Pilihan tidak valid. Pilih 1, 2, atau 0.")

    print("\n========== KONFIRMASI PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran_dipilih.get('id_pembayaran', '-')}")
    print(f"Periode       : {pembayaran_dipilih.get('bulan', '-')}")
    print(f"Metode        : {metode}")
    print(
        f"Jumlah        : "
        f"{format_rupiah(pembayaran_dipilih.get('jumlah_bayar', ''))}"
    )
    print("===========================================")

    if not konfirmasi("\nAjukan pembayaran sekarang? (y/n): "):
        print("\nPengajuan pembayaran dibatalkan.")
        return

    # Simpan data lama untuk pemulihan jika penyimpanan gagal.
    status_lama = pembayaran_dipilih.get("status", "")
    tanggal_lama = pembayaran_dipilih.get("tanggal_bayar", "")
    metode_lama = pembayaran_dipilih.get("metode_pembayaran", "")

    pembayaran_dipilih["metode_pembayaran"] = metode
    pembayaran_dipilih["tanggal_bayar"] = datetime.now().strftime("%Y-%m-%d")
    pembayaran_dipilih["status"] = "Menunggu Verifikasi"

    if simpan_pembayaran(data):
        print("\n[SUKSES] Pengajuan pembayaran berhasil!")
        print("Status: Menunggu Verifikasi")
        print("Silakan tunggu konfirmasi dari pemilik kos.")

    else:
        pembayaran_dipilih["status"] = status_lama
        pembayaran_dipilih["tanggal_bayar"] = tanggal_lama
        pembayaran_dipilih["metode_pembayaran"] = metode_lama

        print("\n[GAGAL] Pengajuan pembayaran tidak dapat disimpan.")
        print("Silakan coba kembali nanti.")


def menu_pembayaran(id_penghuni):
    cek_akses("penghuni")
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
            print("[GAGAL] Pilihan menu tidak valid.")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        menu_pembayaran(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
