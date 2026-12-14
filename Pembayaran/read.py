
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from helper import baca_pembayaran


def format_rupiah(jumlah):
    try:
        angka = int(jumlah or 0)
        return "Rp" + f"{angka:,}".replace(",", ".")
    except (ValueError, TypeError):
        return "Tidak valid"


def tampilkan_tabel_pembayaran(data):
    print("\n" + "=" * 135)
    print("                         DATA PEMBAYARAN TEMAN KOS")
    print("=" * 135)

    if not data:
        print("Belum ada data pembayaran.")
        print("=" * 135)
        return

    print(
        f"{'ID BAYAR':<12}"
        f"{'ID PENGHUNI':<14}"
        f"{'NAMA PENGHUNI':<20}"
        f"{'KAMAR':<10}"
        f"{'JUMLAH':<16}"
        f"{'PERIODE':<20}"
        f"{'TGL BAYAR':<14}"
        f"{'METODE':<14}"
        f"{'STATUS':<20}"
    )

    print("-" * 135)

    for p in data:
        print(
            f"{(p.get('id_pembayaran') or ''):<12}"
            f"{(p.get('id_penghuni') or ''):<14}"
            f"{(p.get('nama_penghuni') or '')[:18]:<20}"
            f"{(p.get('no_kamar') or ''):<10}"
            f"{format_rupiah(p.get('jumlah_bayar') or ''):<16}"
            f"{(p.get('bulan') or '')[:18]:<20}"
            f"{p.get('tanggal_bayar') or '-':<14}"
            f"{p.get('metode_pembayaran') or '-':<14}"
            f"{(p.get('status') or ''):<20}"
        )

    print("=" * 135)
    print(f"Total data pembayaran: {len(data)}")


def filter_status(data):
    while True:
        print("\n========== FILTER STATUS PEMBAYARAN ==========")
        print("1. Belum Lunas")
        print("2. Menunggu Verifikasi")
        print("3. Lunas")
        print("0. Kembali")
        
        pilihan = input("Pilih status: ").strip()

        daftar_status = {
            "1": "Belum Lunas",
            "2": "Menunggu Verifikasi",
            "3": "Lunas"
        }

        if pilihan == "0":
            return

        if pilihan not in daftar_status:
            print("[GAGAL] Pilihan status tidak valid.")
            continue

        status_pilihan = daftar_status[pilihan]

        hasil = [
            p for p in data
            if (p.get("status") or "").strip().lower()
            == status_pilihan.lower()
        ]

        print(f"\nFilter Status: {status_pilihan}")
        tampilkan_tabel_pembayaran(hasil)
        input("\nTekan Enter untuk kembali...")
        return


def filter_periode(data):
    while True:
        bulan = input(
            "\nMasukkan periode pembayaran (0 untuk kembali): "
        ).strip()

        if bulan == "0":
            return

        if not bulan:
            print("[GAGAL] Periode tidak boleh kosong.")
            continue

        hasil = [
            p for p in data
            if (p.get("bulan") or "").strip().lower() == bulan.lower()
        ]

        print(f"\nFilter Periode: {bulan}")
        tampilkan_tabel_pembayaran(hasil)
        input("\nTekan Enter untuk kembali...")
        return


def lihat_pembayaran():
    while True:
        print("\n========== DATA PEMBAYARAN ==========")
        print("1. Lihat Semua Pembayaran")
        print("2. Filter Berdasarkan Status")
        print("3. Filter Berdasarkan Periode")
        print("0. Kembali")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            data = baca_pembayaran()
            tampilkan_tabel_pembayaran(data)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "2":
            data = baca_pembayaran()
            filter_status(data)

        elif pilihan == "3":
            data = baca_pembayaran()
            filter_periode(data)

        elif pilihan == "0":
            print("Kembali ke menu Pembayaran...")
            return

        else:
            print("[GAGAL] Pilihan tidak valid.")


if __name__ == "__main__":
    lihat_pembayaran()
