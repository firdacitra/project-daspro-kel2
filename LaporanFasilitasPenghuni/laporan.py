
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

from LaporanFasilitasPenghuni.helper import (
    cari_laporan_penghuni,
    nama_fasilitas
)

from DataFasilitas.laporan_fasilitas import kirim_laporan


def tampilkan_laporan(id_penghuni):
    data = cari_laporan_penghuni(id_penghuni)

    print("\n" + "=" * 105)
    print("                 DAFTAR LAPORAN KERUSAKAN FASILITAS")
    print("=" * 105)

    if not data:
        print("Belum ada laporan kerusakan yang pernah dikirim.")
        print("=" * 105)
        input("\nTekan Enter untuk kembali...")
        return

    print(
        f"{'No':<5}"
        f"{'ID Laporan':<15}"
        f"{'Fasilitas':<25}"
        f"{'Tanggal':<16}"
        f"{'Status':<30}"
    )

    print("-" * 105)

    for nomor, laporan in enumerate(data, start=1):
        id_fasilitas = laporan.get("id_fasilitas") or "-"
        fasilitas = nama_fasilitas(id_fasilitas)

        print(
            f"{nomor:<5}"
            f"{laporan.get('id_laporan') or '-':<15}"
            f"{fasilitas[:24]:<25}"
            f"{laporan.get('tanggal_laporan') or '-':<16}"
            f"{laporan.get('status') or '-':<30}"
        )

    print("=" * 105)

    input("\nTekan Enter untuk kembali...")


def tampilkan_detail_laporan(id_penghuni):
    data = cari_laporan_penghuni(id_penghuni)

    if not data:
        print("\nBelum ada laporan kerusakan.")
        input("\nTekan Enter untuk kembali...")
        return

    id_cari = input(
        "\nMasukkan ID laporan (0 untuk kembali): "
    ).strip().upper()

    if id_cari == "0":
        return

    ditemukan = None

    for laporan in data:
        id_laporan = (
            laporan.get("id_laporan") or ""
        ).strip().upper()

        if id_laporan == id_cari:
            ditemukan = laporan
            break

    if ditemukan is None:
        print("\n[GAGAL] Laporan tidak ditemukan.")
        input("\nTekan Enter untuk kembali...")
        return

    print("\n" + "=" * 55)
    print("              DETAIL LAPORAN KERUSAKAN")
    print("=" * 55)

    print(f"ID Laporan      : {ditemukan.get('id_laporan') or '-'}")
    print(
        f"Nama Fasilitas  : "
        f"{nama_fasilitas(ditemukan.get('id_fasilitas') or '')}"
    )
    print(f"Tanggal Laporan : {ditemukan.get('tanggal_laporan') or '-'}")
    print(f"Deskripsi       : {ditemukan.get('deskripsi') or '-'}")
    print(f"Status          : {ditemukan.get('status') or '-'}")
    print(f"Catatan Admin   : {ditemukan.get('catatan_admin') or '-'}")

    print("=" * 55)

    input("\nTekan Enter untuk kembali...")


def menu_laporan_penghuni(id_penghuni):
    cek_akses("penghuni")
    while True:
        print("\n" + "=" * 55)
        print("             LAPORAN KERUSAKAN FASILITAS")
        print("=" * 55)
        print("1. Kirim Laporan Kerusakan")
        print("2. Lihat Daftar Laporan")
        print("3. Lihat Detail dan Status Laporan")
        print("0. Kembali")
        print("=" * 55)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            kirim_laporan(id_penghuni)

        elif pilihan == "2":
            tampilkan_laporan(id_penghuni)

        elif pilihan == "3":
            tampilkan_detail_laporan(id_penghuni)

        elif pilihan == "0":
            return

        else:
            print("\n[GAGAL] Pilihan tidak valid.")
            input("Tekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    print("File ini harus dipanggil melalui dashboard penghuni.")
