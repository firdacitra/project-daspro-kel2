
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


def hapus_pembayaran():
    while True:
        print("\n========== HAPUS DATA PEMBAYARAN ==========")

        data = baca_pembayaran()

        if not data:
            print("Belum ada data pembayaran.")
            return

        tampilkan_tabel_pembayaran(data)

        id_cari = input(
            "\nMasukkan ID Pembayaran yang ingin dihapus "
            "(0 untuk kembali): "
        ).strip().upper()

        if id_cari == "0":
            print("Kembali ke menu pembayaran...")
            return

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

        status = (pembayaran.get("status") or "").strip().lower()

        if status == "lunas":
            print(
                "\n[GAGAL] Pembayaran berstatus Lunas tidak dapat dihapus."
            )
            print("Data tersebut merupakan riwayat pembayaran penghuni.")

        elif status == "menunggu verifikasi":
            print(
                "\n[GAGAL] Pembayaran masih Menunggu Verifikasi."
            )
            print("Selesaikan proses verifikasi terlebih dahulu.")

        elif status != "belum lunas":
            print("\n[GAGAL] Status pembayaran tidak dikenali.")
            print("Data tidak dapat dihapus demi keamanan.")

        else:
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
            print(f"Status        : {pembayaran.get('status') or ''}")
            print("========================================")

            if konfirmasi("\nYakin ingin menghapus tagihan ini? (y/n): ") == "y":
                if konfirmasi(
                    "Konfirmasi sekali lagi penghapusan? (y/n): "
                ) == "y":
                    data_baru = [
                        p for p in data
                        if (p.get("id_pembayaran") or "").strip().upper()
                        != id_cari
                    ]

                    try:
                        simpan_pembayaran(data_baru)
                        print(
                            "\n[SUKSES] Data tagihan berhasil dihapus."
                        )

                    except (OSError, csv.Error) as error:
                        print(
                            f"\n[GAGAL] Data tidak dapat dihapus: {error}"
                        )

                else:
                    print("\nPenghapusan dibatalkan.")

            else:
                print("\nPenghapusan dibatalkan.")

        if konfirmasi("\nHapus data pembayaran lainnya? (y/n): ") == "n":
            print("Kembali ke menu pembayaran...")
            return


if __name__ == "__main__":
    hapus_pembayaran()
