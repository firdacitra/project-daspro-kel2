
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from helper import (
    baca_penghuni,
    baca_properti,
    tampilkan_tabel_penghuni
)


def tampilkan_daftar_properti(data):
    print("\n" + "=" * 65)
    print("                  DAFTAR PROPERTI KOS")
    print("=" * 65)

    if not data:
        print("Belum ada data properti.")
        print("=" * 65)
        return False

    print(f"{'ID PROPERTI':<18}{'NAMA KOS':<30}")
    print("-" * 65)

    for properti in data:
        print(
            f"{(properti.get('id_properti') or ''):<18}"
            f"{(properti.get('nama_kos') or ''):<30}"
        )

    print("=" * 65)
    return True


def pilih_properti():
    while True:
        data_properti = baca_properti()

        if not tampilkan_daftar_properti(data_properti):
            input("\nTekan Enter untuk kembali...")
            return None

        id_properti = input(
            "\nMasukkan ID properti (0 untuk kembali): "
        ).strip()

        if id_properti == "0":
            return None

        properti = next(
            (
                p for p in data_properti
                if (p.get("id_properti") or "").strip().lower()
                == id_properti.lower()
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan. Silakan coba lagi.")


def filter_penghuni(data):
    while True:
        print("\n========== FILTER DATA PENGHUNI ==========")
        print("1. Semua Penghuni")
        print("2. Penghuni Aktif")
        print("3. Penghuni Tidak Aktif")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            hasil = data

        elif pilihan == "2":
            hasil = [
                p for p in data
                if (p.get("status") or "").strip().lower() == "aktif"
            ]

        elif pilihan == "3":
            hasil = [
                p for p in data
                if (p.get("status") or "").strip().lower() == "tidak aktif"
            ]

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid. Silakan pilih kembali.")
            continue

        tampilkan_tabel_penghuni(hasil)
        input("\nTekan Enter untuk kembali ke filter...")


def tampilkan_penghuni():
    while True:
        print("\n========== LIHAT DATA PENGHUNI ==========")
        print("1. Lihat Berdasarkan Properti")
        print("2. Lihat Semua Properti")
        print("0. Kembali ke Menu Data Penghuni")
        print("=========================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            properti = pilih_properti()

            if properti is None:
                continue

            id_properti = (properti.get("id_properti") or "").strip()

            data = [
                p for p in baca_penghuni()
                if (p.get("id_properti") or "").strip().lower()
                == id_properti.lower()
            ]

            while True:
                print(
                    f"\n========== PENGHUNI "
                    f"{(properti.get('nama_kos') or '').upper()} =========="
                )
                print("1. Semua Penghuni")
                print("2. Penghuni Aktif")
                print("3. Penghuni Tidak Aktif")
                print("0. Kembali ke Pilihan Properti")

                filter_data = input("Pilih menu: ").strip()

                if filter_data == "1":
                    hasil = data

                elif filter_data == "2":
                    hasil = [
                        p for p in data
                        if (p.get("status") or "").strip().lower() == "aktif"
                    ]

                elif filter_data == "3":
                    hasil = [
                        p for p in data
                        if (p.get("status") or "").strip().lower()
                        == "tidak aktif"
                    ]

                elif filter_data == "0":
                    break

                else:
                    print("[GAGAL] Pilihan tidak valid.")
                    continue

                tampilkan_tabel_penghuni(hasil)
                input("\nTekan Enter untuk melanjutkan...")

                # Baca ulang agar perubahan terbaru ikut ditampilkan
                data = [
                    p for p in baca_penghuni()
                    if (p.get("id_properti") or "").strip().lower()
                    == id_properti.lower()
                ]

        elif pilihan == "2":
            while True:
                data = baca_penghuni()
                filter_penghuni(data)

                # Kembali ke menu utama setelah filter selesai
                break

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid. Silakan coba lagi.")


if __name__ == "__main__":
    tampilkan_penghuni()
