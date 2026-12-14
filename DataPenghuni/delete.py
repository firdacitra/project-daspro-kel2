
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from datetime import datetime

from helper import (
    baca_penghuni,
    simpan_penghuni,
    ubah_status_kamar,
    tanggal_valid,
    tampilkan_tabel_penghuni
)


def konfirmasi(pesan):
    while True:
        pilihan = input(pesan).strip().lower()

        if pilihan in ["y", "n"]:
            return pilihan

        print("[GAGAL] Masukkan y atau n.")


def pilih_penghuni(data):
    while True:
        id_cari = input(
            "\nMasukkan ID penghuni (0 untuk kembali): "
        ).strip()

        if id_cari == "0":
            return None

        penghuni = next(
            (
                p for p in data
                if p.get("id_penghuni", "").strip().lower()
                == id_cari.lower()
            ),
            None
        )

        if penghuni is None:
            print("[GAGAL] ID penghuni tidak ditemukan.")
            continue

        if penghuni.get("status", "").strip().lower() != "aktif":
            print("[GAGAL] Penghuni sudah tidak aktif.")
            continue

        return penghuni


def input_tanggal_keluar(tanggal_masuk):
    try:
        tanggal_masuk_date = datetime.strptime(
            tanggal_masuk, "%Y-%m-%d"
        ).date()
    except (ValueError, TypeError):
        print(
            "[GAGAL] Tanggal masuk pada data penghuni tidak valid. "
            "Periksa data terlebih dahulu."
        )
        return None

    hari_ini = datetime.today().date()

    while True:
        tanggal_keluar = input(
            "\nTanggal keluar (YYYY-MM-DD): "
        ).strip()

        if not tanggal_valid(tanggal_keluar):
            print("[GAGAL] Format tanggal harus YYYY-MM-DD.")
            continue

        tanggal_keluar_date = datetime.strptime(
            tanggal_keluar, "%Y-%m-%d"
        ).date()

        if tanggal_keluar_date < tanggal_masuk_date:
            print(
                "[GAGAL] Tanggal keluar tidak boleh sebelum "
                "tanggal masuk."
            )
            continue

        if tanggal_keluar_date < hari_ini:
            print(
                "[GAGAL] Tanggal keluar tidak boleh sebelum hari ini."
            )
            continue

        return tanggal_keluar


def hapus_penghuni():
    while True:
        data = baca_penghuni()

        print("\n========== NONAKTIFKAN PENGHUNI ==========")
        tampilkan_tabel_penghuni(data)

        if not data:
            input("\nTekan Enter untuk kembali...")
            return

        penghuni = pilih_penghuni(data)

        if penghuni is None:
            return

        print("\nData penghuni yang akan dinonaktifkan:")
        tampilkan_tabel_penghuni([penghuni])

        if konfirmasi(
            "\nYakin ingin menonaktifkan penghuni ini? (y/n): "
        ) == "n":
            print("Proses dibatalkan.")
            continue

        tanggal_keluar = input_tanggal_keluar(
            penghuni.get("tanggal_masuk", "")
        )

        if tanggal_keluar is None:
            input("\nTekan Enter untuk kembali...")
            continue

        if konfirmasi(
            "\nSimpan penonaktifan penghuni? (y/n): "
        ) == "n":
            print("Proses penonaktifan dibatalkan.")
            continue

        # Simpan kondisi lama untuk mengantisipasi kegagalan
        penghuni_lama = penghuni.copy()

        penghuni["tanggal_keluar"] = tanggal_keluar
        penghuni["status"] = "Tidak Aktif"

        try:
            simpan_penghuni(data)
        except OSError as error:
            print(f"\n[GAGAL] Data penghuni tidak tersimpan: {error}")
            penghuni.update(penghuni_lama)
            continue

        status_kamar_berhasil = ubah_status_kamar(
            penghuni.get("no_kamar", ""),
            penghuni.get("id_properti", ""),
            "Tersedia"
        )

        if not status_kamar_berhasil:
            # Kembalikan status penghuni jika kamar gagal diperbarui
            penghuni.update(penghuni_lama)

            try:
                simpan_penghuni(data)
            except OSError as error:
                print(
                    "[PERINGATAN] Status kamar gagal diperbarui dan "
                    "data penghuni gagal dipulihkan: "
                    f"{error}"
                )
                return

            print(
                "\n[GAGAL] Status kamar tidak berhasil diperbarui. "
                "Penonaktifan dibatalkan."
            )
            continue

        print("\n[SUKSES] Penghuni berhasil dinonaktifkan.")
        print(f"ID Penghuni : {penghuni.get('id_penghuni', '')}")
        print(f"Nama        : {penghuni.get('nama', '')}")
        print(f"Tgl Keluar  : {tanggal_keluar}")
        print("Status      : Tidak Aktif")
        print("Status kamar: Tersedia")

        if konfirmasi(
            "\nNonaktifkan penghuni lainnya? (y/n): "
        ) == "n":
            return


if __name__ == "__main__":
    hapus_penghuni()
