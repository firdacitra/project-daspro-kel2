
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
from pathlib import Path

from kamar_data import baca_kamar

FOLDER = Path(__file__).resolve().parent
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"


def format_rupiah(angka):
    return f"Rp {int(angka or 0):,}".replace(",", ".")


def baca_properti():
    if not FILE_PROPERTI.exists():
        return []

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {k: (v or "") for k, v in row.items() if k is not None}
            for row in reader
        ]


def tampilkan_daftar_properti(data_properti):
    if not data_properti:
        print("\n[INFO] Belum ada data properti.")
        return

    print("\n==================== DAFTAR PROPERTI ====================")
    print(f"{'ID Properti':<15} | {'Nama Kos':<25}")
    print("-" * 45)

    for properti in data_properti:
        print(
            f"{(properti.get('id_properti') or ''):<15} | "
            f"{(properti.get('nama_kos') or ''):<25}"
        )


def pilih_properti():
    while True:
        data_properti = baca_properti()

        if not data_properti:
            print("\n[INFO] Belum ada data properti.")
            return None

        tampilkan_daftar_properti(data_properti)

        id_properti = input(
            "\nMasukkan ID properti (Enter untuk kembali): "
        ).strip()

        if not id_properti:
            return None

        properti = next(
            (
                p for p in data_properti
                if (p.get("id_properti") or "").strip().lower() == id_properti.lower()
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan. Silakan masukkan ulang.")


def tampilkan_tabel(daftar_kamar):
    if not daftar_kamar:
        print("\n[INFO] Belum ada data kamar.")
        return

    judul = [
        "ID", "ID Properti", "Nomor Kamar",
        "Tipe Kamar", "Harga Sewa", "Status Ketersediaan"
    ]

    baris = []

    for kamar in daftar_kamar:
        baris.append([
            (kamar.get("id_kamar") or ""),
            (kamar.get("id_properti") or "-"),
            (kamar.get("nomor_kamar") or ""),
            (kamar.get("tipe_kamar") or ""),
            format_rupiah(kamar.get("harga_sewa") or 0),
            (kamar.get("status_ketersediaan") or "")
        ])

    lebar = [len(teks) for teks in judul]

    for isi_baris in baris:
        for i in range(len(judul)):
            lebar[i] = max(lebar[i], len(str(isi_baris[i])))

    print()
    print(" | ".join(judul[i].ljust(lebar[i]) for i in range(len(judul))))
    print("-+-".join("-" * lebar[i] for i in range(len(judul))))

    for isi_baris in baris:
        print(
            " | ".join(
                str(isi_baris[i]).ljust(lebar[i])
                for i in range(len(judul))
            )
        )


def tampilkan_ringkasan(daftar_kamar):
    total = len(daftar_kamar)

    tersedia = sum(
        1 for kamar in daftar_kamar
        if (kamar.get("status_ketersediaan") or "").strip().lower() == "tersedia"
    )

    terisi = sum(
        1 for kamar in daftar_kamar
        if (kamar.get("status_ketersediaan") or "").strip().lower() == "terisi"
    )

    print(
        f"\nTotal kamar: {total} | "
        f"Tersedia: {tersedia} | Terisi: {terisi}"
    )


def cari_kamar(daftar_kamar):
    print("\n==================== CARI KAMAR ====================")

    while True:
        kata = input(
            "Masukkan nomor kamar (Enter untuk kembali): "
        ).strip().lower()

        if not kata:
            return

        hasil = [
            kamar for kamar in daftar_kamar
            if kata in (kamar.get("nomor_kamar") or "").strip().lower()
        ]

        if hasil:
            tampilkan_tabel(hasil)
        else:
            print("[INFO] Kamar tidak ditemukan. Silakan cari lagi.")


def menu_kamar_properti(properti):
    id_properti = properti["id_properti"]

    while True:
        daftar_kamar = [
            kamar for kamar in baca_kamar()
            if (kamar.get("id_properti") or "").strip().lower()
            == (id_properti or "").strip().lower()
        ]

        print("\n==================== DAFTAR KAMAR ====================")
        print(f"Properti: {properti['nama_kos']}")
        print(f"ID Properti: {id_properti}")
        print("1. Semua kamar")
        print("2. Kamar tersedia")
        print("3. Kamar terisi")
        print("4. Cari kamar berdasarkan nomor")
        print("5. Pilih properti lain")
        print("0. Kembali ke menu utama")

        pilihan = input("Pilih opsi (0-5): ").strip()

        if pilihan == "1":
            tampilkan_tabel(daftar_kamar)
            tampilkan_ringkasan(daftar_kamar)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == "2":
            hasil = [
                kamar for kamar in daftar_kamar
                if (kamar.get("status_ketersediaan") or "").strip().lower()
                == "tersedia"
            ]
            tampilkan_tabel(hasil)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == "3":
            hasil = [
                kamar for kamar in daftar_kamar
                if (kamar.get("status_ketersediaan") or "").strip().lower()
                == "terisi"
            ]
            tampilkan_tabel(hasil)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == "4":
            cari_kamar(daftar_kamar)

        elif pilihan == "5":
            return "pilih_lain"

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid. Silakan pilih opsi 0-5.")


def lihat_kamar():
    while True:
        properti = pilih_properti()

        if properti is None:
            return

        hasil = menu_kamar_properti(properti)

        if hasil != "pilih_lain":
            return


if __name__ == "__main__":
    lihat_kamar()
