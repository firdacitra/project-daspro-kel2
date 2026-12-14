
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
import os

from helper import (
    baca_pembayaran,
    simpan_pembayaran,
    generate_id
)

FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE_PENGHUNI = os.path.join(
    os.path.dirname(FOLDER),
    "DataPenghuni",
    "data_penghuni.csv"
)

FILE_KAMAR = os.path.join(
    os.path.dirname(FOLDER),
    "DataKamar",
    "kamar.csv"
)


def baca_data_csv(file_path):
    if not os.path.exists(file_path):
        print(f"[GAGAL] File tidak ditemukan: {file_path}")
        return []

    try:
        with open(
            file_path,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file)
            return [
                {k: (v or "") for k, v in row.items() if k is not None}
                for row in reader
            ]

    except (OSError, csv.Error) as error:
        print(f"[GAGAL] Tidak dapat membaca file: {error}")
        return []


def tampilkan_penghuni_aktif(data):
    print("\n" + "=" * 90)
    print("                         DATA PENGHUNI AKTIF")
    print("=" * 90)

    if not data:
        print("Belum ada penghuni aktif.")
        print("=" * 90)
        return

    print(
        f"{'ID PENGHUNI':<15}"
        f"{'NAMA':<25}"
        f"{'NO HP':<16}"
        f"{'ID PROPERTI':<15}"
        f"{'NO KAMAR':<12}"
    )
    print("-" * 90)

    for penghuni in data:
        print(
            f"{(penghuni.get('id_penghuni') or ''):<15}"
            f"{(penghuni.get('nama') or '')[:23]:<25}"
            f"{(penghuni.get('no_hp') or ''):<16}"
            f"{(penghuni.get('id_properti') or ''):<15}"
            f"{(penghuni.get('no_kamar') or ''):<12}"
        )

    print("=" * 90)


def pilih_penghuni(data):
    while True:
        cari = input(
            "\nMasukkan ID atau Nama Penghuni (0 untuk kembali): "
        ).strip()

        if cari == "0":
            return None

        if not cari:
            print("[GAGAL] ID atau nama tidak boleh kosong.")
            continue

        hasil_cari = [
            p for p in data
            if (
                cari.lower() == (p.get("id_penghuni") or "").strip().lower()
                or cari.lower() in (p.get("nama") or "").strip().lower()
            )
        ]

        if not hasil_cari:
            print("[GAGAL] Penghuni tidak ditemukan.")
            continue

        if len(hasil_cari) == 1:
            return hasil_cari[0]

        print("\nDitemukan beberapa penghuni:")
        tampilkan_penghuni_aktif(hasil_cari)

        while True:
            id_pilihan = input(
                "Masukkan ID penghuni yang dimaksud (0 untuk batal): "
            ).strip().upper()

            if id_pilihan == "0":
                break

            penghuni = next(
                (
                    p for p in hasil_cari
                    if (p.get("id_penghuni") or "").strip().upper()
                    == id_pilihan
                ),
                None
            )

            if penghuni:
                return penghuni

            print("[GAGAL] ID tidak sesuai dengan hasil pencarian.")


def cari_kamar_penghuni(penghuni, data_kamar):
    id_properti = (penghuni.get("id_properti") or "").strip()
    no_kamar = (penghuni.get("no_kamar") or "").strip()

    for kamar in data_kamar:
        if (
            (kamar.get("id_properti") or "").strip().lower()
            == id_properti.lower()
            and (kamar.get("nomor_kamar") or "").strip().lower()
            == no_kamar.lower()
        ):
            return kamar

    return None


def format_rupiah(jumlah):
    return "Rp" + f"{jumlah:,}".replace(",", ".")


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()

        if jawaban in ["y", "n"]:
            return jawaban

        print("[GAGAL] Masukkan y atau n.")


def tambah_pembayaran():
    while True:
        print("\n========== TAMBAH TAGIHAN SEWA KOS ==========")

        data_penghuni = baca_data_csv(FILE_PENGHUNI)

        penghuni_aktif = [
            p for p in data_penghuni
            if (p.get("status") or "").strip().lower() == "aktif"
        ]

        if not penghuni_aktif:
            print("Belum ada data penghuni aktif.")
            return

        tampilkan_penghuni_aktif(penghuni_aktif)

        penghuni_dipilih = pilih_penghuni(penghuni_aktif)

        if penghuni_dipilih is None:
            print("Kembali ke menu pembayaran...")
            return

        id_penghuni = (penghuni_dipilih.get("id_penghuni") or "").strip()
        id_properti = (penghuni_dipilih.get("id_properti") or "").strip()
        no_kamar = (penghuni_dipilih.get("no_kamar") or "").strip()

        if not id_properti or not no_kamar:
            print("[GAGAL] Data properti atau nomor kamar penghuni belum lengkap.")
            continue

        print("\n========== DATA PENGHUNI TERPILIH ==========")
        print(f"ID Penghuni : {id_penghuni}")
        print(f"Nama        : {penghuni_dipilih.get('nama') or ''}")
        print(f"ID Properti : {id_properti}")
        print(f"No. Kamar   : {no_kamar}")

        data_kamar = baca_data_csv(FILE_KAMAR)

        if not data_kamar:
            print("[GAGAL] Data kamar belum tersedia.")
            return

        kamar_dipilih = cari_kamar_penghuni(
            penghuni_dipilih,
            data_kamar
        )

        if not kamar_dipilih:
            print("[GAGAL] Kamar penghuni tidak ditemukan pada properti tersebut.")
            continue

        try:
            harga_sewa = int(
                (kamar_dipilih.get("harga_sewa") or "")
                .replace("Rp", "")
                .replace(".", "")
                .replace(",", "")
                .replace(" ", "")
            )

            if harga_sewa <= 0:
                print("[GAGAL] Harga sewa kamar harus lebih dari nol.")
                continue

        except (ValueError, AttributeError):
            print("[GAGAL] Format harga sewa kamar tidak valid.")
            continue

        print("\n========== INFORMASI TAGIHAN ==========")
        print(f"Nama Kamar  : {kamar_dipilih.get('nomor_kamar') or ''}")
        print(f"Harga Sewa  : {format_rupiah(harga_sewa)}")

        data_pembayaran = baca_pembayaran()

        while True:
            bulan = input(
                "\nPeriode tagihan (contoh: Desember 2026): "
            ).strip()

            if not bulan:
                print("[GAGAL] Periode tagihan tidak boleh kosong.")
                continue

            tagihan_sama = any(
                (p.get("id_penghuni") or "").strip().upper() == id_penghuni.upper()
                and (p.get("bulan") or "").strip().lower() == bulan.lower()
                for p in data_pembayaran
            )

            if tagihan_sama:
                print("[GAGAL] Tagihan untuk periode tersebut sudah terdaftar.")

                if konfirmasi("Ingin mencoba periode lain? (y/n): ") == "y":
                    continue

                bulan = None
                break

            break

        if bulan is None:
            if konfirmasi("\nTambah tagihan untuk penghuni lain? (y/n): ") == "y":
                continue
            return

        pembayaran_baru = {
            "id_pembayaran": generate_id(),
            "id_penghuni": id_penghuni,
            "nama_penghuni": penghuni_dipilih.get("nama") or "",
            "no_kamar": no_kamar,
            "jumlah_bayar": str(harga_sewa),
            "bulan": bulan,
            "tanggal_bayar": "",
            "metode_pembayaran": "",
            "status": "Belum Lunas"
        }

        print("\n========== KONFIRMASI TAGIHAN ==========")
        print(f"ID Pembayaran  : {pembayaran_baru['id_pembayaran']}")
        print(f"Nama Penghuni  : {pembayaran_baru['nama_penghuni']}")
        print(f"No. Kamar      : {pembayaran_baru['no_kamar']}")
        print(f"Jumlah Tagihan : {format_rupiah(harga_sewa)}")
        print(f"Periode        : {bulan}")
        print(f"Status         : {pembayaran_baru['status']}")
        print("========================================")

        if konfirmasi("Simpan tagihan? (y/n): ") == "y":
            try:
                data_pembayaran.append(pembayaran_baru)
                simpan_pembayaran(data_pembayaran)
                print("\n[SUKSES] Tagihan berhasil ditambahkan!")

            except (OSError, csv.Error) as error:
                print(f"\n[GAGAL] Tagihan tidak dapat disimpan: {error}")

        else:
            print("\nPenambahan tagihan dibatalkan.")

        if konfirmasi("\nTambah tagihan lainnya? (y/n): ") == "n":
            return


if __name__ == "__main__":
    tambah_pembayaran()
