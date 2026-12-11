
from datetime import datetime

from DataPenghuni.helper import (
    baca_penghuni,
    simpan_penghuni,
    ubah_status_kamar,
    tanggal_valid,
    tampilkan_tabel_penghuni
)


def hapus_penghuni():
    while True:
        data = baca_penghuni()

        print("\n========== NONAKTIFKAN PENGHUNI ==========")
        tampilkan_tabel_penghuni(data)

        if not data:
            input("\nTekan Enter untuk kembali...")
            return

        id_cari = input(
            "\nMasukkan ID penghuni (0 untuk kembali): "
        ).strip()

        if id_cari == "0":
            return

        penghuni = next(
            (
                p for p in data
                if p.get("id_penghuni", "").lower() == id_cari.lower()
            ),
            None
        )

        if penghuni is None:
            print("[GAGAL] ID penghuni tidak ditemukan.")
            continue

        if penghuni.get("status", "").lower() != "aktif":
            print("[GAGAL] Penghuni sudah tidak aktif.")
            continue

        print("\nData penghuni yang akan dinonaktifkan:")
        tampilkan_tabel_penghuni([penghuni])

        konfirmasi = input(
            "\nYakin ingin menonaktifkan penghuni ini? (y/n): "
        ).strip().lower()

        if konfirmasi != "y":
            print("Proses dibatalkan.")
            continue

        while True:
            tanggal_keluar = input(
                "Tanggal keluar (YYYY-MM-DD): "
            ).strip()

            if not tanggal_valid(tanggal_keluar):
                print("[GAGAL] Format tanggal harus YYYY-MM-DD.")
                continue

            tanggal_masuk = datetime.strptime(
                penghuni["tanggal_masuk"], "%Y-%m-%d"
            ).date()

            tanggal_keluar_date = datetime.strptime(
                tanggal_keluar, "%Y-%m-%d"
            ).date()

            if tanggal_keluar_date < tanggal_masuk:
                print("[GAGAL] Tanggal keluar tidak boleh sebelum tanggal masuk.")
                continue

            break

        penghuni["tanggal_keluar"] = tanggal_keluar
        penghuni["status"] = "Tidak Aktif"

        simpan_penghuni(data)

        ubah_status_kamar(
            penghuni["no_kamar"],
            penghuni["id_properti"],
            "Tersedia"
        )

        print("\n[SUKSES] Penghuni berhasil dinonaktifkan.")
        print("Status kamar telah diubah menjadi Tersedia.")

        ulang = input(
            "\nNonaktifkan penghuni lainnya? (y/n): "
        ).strip().lower()

        if ulang != "y":
            return
