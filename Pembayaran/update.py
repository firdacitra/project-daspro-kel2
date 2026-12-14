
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


def pilih_pembayaran(data):
    while True:
        cari = input(
            "\nMasukkan ID Pembayaran atau Nama Penghuni "
            "(0 untuk kembali): "
        ).strip()

        if cari == "0":
            return None

        if not cari:
            print("[GAGAL] ID atau nama tidak boleh kosong.")
            continue

        hasil_cari = [
            p for p in data
            if (
                cari.lower()
                == (p.get("id_pembayaran") or "").strip().lower()
                or cari.lower()
                in (p.get("nama_penghuni") or "").strip().lower()
            )
        ]

        if not hasil_cari:
            print("[GAGAL] Data pembayaran tidak ditemukan.")
            continue

        if len(hasil_cari) == 1:
            return hasil_cari[0]

        print("\nDitemukan beberapa pembayaran:")
        tampilkan_tabel_pembayaran(hasil_cari)

        while True:
            id_pilihan = input(
                "\nMasukkan ID Pembayaran yang ingin diubah "
                "(0 untuk kembali): "
            ).strip().upper()

            if id_pilihan == "0":
                break

            pembayaran = next(
                (
                    p for p in hasil_cari
                    if (p.get("id_pembayaran") or "").strip().upper()
                    == id_pilihan
                ),
                None
            )

            if pembayaran:
                return pembayaran

            print("[GAGAL] ID tidak sesuai dengan hasil pencarian.")


def tampilkan_detail(pembayaran):
    print("\n========== DETAIL PEMBAYARAN ==========")
    print(f"ID Pembayaran : {pembayaran.get('id_pembayaran') or ''}")
    print(f"Nama Penghuni : {pembayaran.get('nama_penghuni') or ''}")
    print(f"No. Kamar     : {pembayaran.get('no_kamar') or ''}")
    print(
        f"Jumlah Tagihan: "
        f"{format_rupiah(pembayaran.get('jumlah_bayar') or '')}"
    )
    print(f"Periode       : {pembayaran.get('bulan') or ''}")
    print(f"Metode        : {pembayaran.get('metode_pembayaran') or '-'}")
    print(f"Tanggal Bayar : {pembayaran.get('tanggal_bayar') or '-'}")
    print(f"Status        : {pembayaran.get('status') or ''}")
    print("=======================================")


def periode_sudah_digunakan(data, pembayaran, periode_baru):
    return any(
        (p.get("id_pembayaran") or "").strip()
        != (pembayaran.get("id_pembayaran") or "").strip()
        and (p.get("id_penghuni") or "").strip().upper()
        == (pembayaran.get("id_penghuni") or "").strip().upper()
        and (p.get("bulan") or "").strip().lower() == periode_baru.lower()
        for p in data
    )


def ubah_pembayaran():
    while True:
        print("\n========== UBAH DATA PEMBAYARAN ==========")

        data = baca_pembayaran()

        if not data:
            print("Belum ada data pembayaran.")
            return

        tampilkan_tabel_pembayaran(data)

        pembayaran = pilih_pembayaran(data)

        if pembayaran is None:
            print("Kembali ke menu pembayaran...")
            return

        tampilkan_detail(pembayaran)

        print("\nKosongkan input jika tidak ingin mengubah periode.")
        print("Status, metode, dan tanggal pembayaran tidak dapat diubah di sini.")

        while True:
            periode_lama = pembayaran.get("bulan") or ""

            periode_baru = input(
                f"\nPeriode tagihan [{periode_lama}]: "
            ).strip()

            if not periode_baru:
                periode_baru = periode_lama
                break

            if periode_sudah_digunakan(
                data,
                pembayaran,
                periode_baru
            ):
                print(
                    "[GAGAL] Tagihan untuk penghuni dan periode tersebut "
                    "sudah terdaftar."
                )
                continue

            break

        if periode_baru == periode_lama:
            print("\nTidak ada perubahan periode.")

        else:
            print("\n========== RINGKASAN PERUBAHAN ==========")
            print(f"ID Pembayaran : {pembayaran.get('id_pembayaran') or ''}")
            print(f"Nama Penghuni : {pembayaran.get('nama_penghuni') or ''}")
            print(f"Periode Lama  : {periode_lama}")
            print(f"Periode Baru  : {periode_baru}")
            print(f"Status        : {pembayaran.get('status') or ''}")
            print("=========================================")

            if konfirmasi("\nSimpan perubahan? (y/n): ") == "y":
                periode_sebelumnya = pembayaran.get("bulan") or ""
                pembayaran["bulan"] = periode_baru

                try:
                    simpan_pembayaran(data)
                    print("\n[SUKSES] Periode tagihan berhasil diperbarui.")

                except (OSError, csv.Error) as error:
                    pembayaran["bulan"] = periode_sebelumnya
                    print(f"\n[GAGAL] Perubahan tidak dapat disimpan: {error}")

            else:
                print("\nPerubahan dibatalkan.")

        if konfirmasi("\nUbah pembayaran lainnya? (y/n): ") == "n":
            print("Kembali ke menu pembayaran...")
            return


if __name__ == "__main__":
    ubah_pembayaran()
