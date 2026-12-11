
from DataPenghuni.helper import (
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
        return False

    print(f"{'ID PROPERTI':<18}{'NAMA KOS':<30}")
    print("-" * 65)

    for properti in data:
        print(
            f"{properti.get('id_properti', ''):<18}"
            f"{properti.get('nama_kos', ''):<30}"
        )

    print("=" * 65)
    return True


def pilih_properti():
    while True:
        data_properti = baca_properti()

        if not tampilkan_daftar_properti(data_properti):
            return None

        id_properti = input(
            "\nMasukkan ID properti (0 untuk kembali): "
        ).strip()

        if id_properti == "0":
            return None

        properti = next(
            (
                p for p in data_properti
                if p.get("id_properti", "").strip().lower()
                == id_properti.lower()
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan.")


def tampilkan_penghuni():
    while True:
        print("\n========== LIHAT DATA PENGHUNI ==========")
        print("1. Lihat Berdasarkan Properti")
        print("2. Lihat Semua Properti")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            properti = pilih_properti()

            if properti is None:
                continue

            id_properti = properti["id_properti"]

            data = [
                p for p in baca_penghuni()
                if p.get("id_properti", "").strip().lower()
                == id_properti.strip().lower()
            ]

            while True:
                print(
                    f"\n========== PENGHUNI {properti['nama_kos'].upper()} =========="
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
                        if p.get("status", "").strip().lower() == "aktif"
                    ]

                elif filter_data == "3":
                    hasil = [
                        p for p in data
                        if p.get("status", "").strip().lower() == "tidak aktif"
                    ]

                elif filter_data == "0":
                    break

                else:
                    print("[GAGAL] Pilihan tidak valid.")
                    continue

                print(f"\nProperti: {properti['nama_kos']}")
                tampilkan_tabel_penghuni(hasil)
                input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == "2":
            data = baca_penghuni()

            while True:
                print("\n========== SEMUA DATA PENGHUNI ==========")
                print("1. Semua Penghuni")
                print("2. Penghuni Aktif")
                print("3. Penghuni Tidak Aktif")
                print("0. Kembali")

                filter_data = input("Pilih menu: ").strip()

                if filter_data == "1":
                    hasil = data

                elif filter_data == "2":
                    hasil = [
                        p for p in data
                        if p.get("status", "").strip().lower() == "aktif"
                    ]

                elif filter_data == "3":
                    hasil = [
                        p for p in data
                        if p.get("status", "").strip().lower() == "tidak aktif"
                    ]

                elif filter_data == "0":
                    break

                else:
                    print("[GAGAL] Pilihan tidak valid.")
                    continue

                tampilkan_tabel_penghuni(hasil)
                input("\nTekan Enter untuk melanjutkan...")

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid.")
