
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

import csv

from helper import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel_pembayaran, format_rupiah


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()

        if jawaban in ["y", "n"]:
            return jawaban

        print("[GAGAL] Masukkan y atau n.")


def tampilkan_detail(pembayaran):
    print("\n========== DETAIL PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran.get('id_pembayaran') or ''}")
    print(f"ID Penghuni   : {pembayaran.get('id_penghuni') or ''}")
    print(f"Nama Penghuni : {pembayaran.get('nama_penghuni') or ''}")
    print(f"No. Kamar     : {pembayaran.get('no_kamar') or ''}")
    print(
        f"Jumlah Bayar  : "
        f"{format_rupiah(pembayaran.get('jumlah_bayar') or '')}"
    )
    print(f"Periode       : {pembayaran.get('bulan') or ''}")
    print(f"Tanggal Bayar : {pembayaran.get('tanggal_bayar') or '-'}")
    print(f"Metode Bayar  : {pembayaran.get('metode_pembayaran') or '-'}")
    print(f"Status        : {pembayaran.get('status') or ''}")
    print("========================================")


def pilih_pembayaran(data):
    while True:
        id_cari = input(
            "\nMasukkan ID Pembayaran yang ingin diverifikasi "
            "(0 untuk kembali): "
        ).strip().upper()

        if id_cari == "0":
            return None

        if not id_cari:
            print("[GAGAL] ID Pembayaran tidak boleh kosong.")
            continue

        pembayaran = next(
            (
                p for p in data
                if (p.get("id_pembayaran") or "").strip().upper() == id_cari
            ),
            None
        )

        if pembayaran is None:
            print("[GAGAL] Data pembayaran tidak ditemukan.")
            continue

        if (pembayaran.get("status") or "").strip().lower() != "menunggu verifikasi":
            print("[GAGAL] Pembayaran tersebut tidak sedang menunggu verifikasi.")
            continue

        return pembayaran


def verifikasi_pembayaran():
    while True:
        print("\n========== VERIFIKASI PEMBAYARAN ==========")

        data = baca_pembayaran()

        data_menunggu = [
            p for p in data
            if (p.get("status") or "").strip().lower()
            == "menunggu verifikasi"
        ]

        if not data_menunggu:
            print("Tidak ada pembayaran yang menunggu verifikasi.")
            return

        tampilkan_tabel_pembayaran(data_menunggu)

        pembayaran = pilih_pembayaran(data_menunggu)

        if pembayaran is None:
            print("Kembali ke menu pembayaran...")
            return

        tampilkan_detail(pembayaran)

        print("\n========== PILIH TINDAKAN ==========")
        print("1. Setujui Pembayaran")
        print("2. Tolak Pembayaran")
        print("0. Kembali")
        print("====================================")

        while True:
            pilihan = input("Pilih tindakan: ").strip()

            if pilihan in ["0", "1", "2"]:
                break

            print("[GAGAL] Pilihan tidak valid.")

        if pilihan == "0":
            print("Verifikasi dibatalkan.")
            return

        if pilihan == "1":
            tindakan = "menyetujui"
            status_baru = "Lunas"

        else:
            tindakan = "menolak"
            status_baru = "Belum Lunas"

        print("\n========== KONFIRMASI VERIFIKASI ==========")
        print(f"ID Pembayaran : {pembayaran.get('id_pembayaran') or ''}")
        print(f"Nama Penghuni : {pembayaran.get('nama_penghuni') or ''}")
        print(f"Tindakan      : {tindakan.capitalize()}")
        print(f"Status Baru   : {status_baru}")
        print("==========================================")

        if konfirmasi("\nLanjutkan proses verifikasi? (y/n): ") == "n":
            print("Proses verifikasi dibatalkan.")

        else:
            status_lama = pembayaran.get("status") or ""
            tanggal_lama = pembayaran.get("tanggal_bayar") or ""
            metode_lama = pembayaran.get("metode_pembayaran") or ""

            pembayaran["status"] = status_baru

            if pilihan == "2":
                pembayaran["tanggal_bayar"] = ""
                pembayaran["metode_pembayaran"] = ""

            try:
                simpan_pembayaran(data)
                print("\n[SUKSES] Verifikasi pembayaran berhasil.")

            except (OSError, csv.Error) as error:
                pembayaran["status"] = status_lama
                pembayaran["tanggal_bayar"] = tanggal_lama
                pembayaran["metode_pembayaran"] = metode_lama

                print(f"\n[GAGAL] Perubahan tidak dapat disimpan: {error}")

        if konfirmasi("\nVerifikasi pembayaran lainnya? (y/n): ") == "n":
            print("Kembali ke menu pembayaran...")
            return


if __name__ == "__main__":
    verifikasi_pembayaran()
