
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

from kamar_data import baca_kamar, simpan_kamar
from read import tampilkan_tabel, format_rupiah

FOLDER = Path(__file__).resolve().parent
PROJECT_DIR = FOLDER.parent
FILE_PROPERTI = PROJECT_DIR / "DataProperti" / "properti.csv"
FILE_PENGHUNI = PROJECT_DIR / "DataPenghuni" / "data_penghuni.csv"


def baca_csv(file_path):
    if not file_path.exists():
        return []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {k: (v or "") for k, v in row.items() if k is not None}
            for row in reader
        ]


def baca_properti():
    return baca_csv(FILE_PROPERTI)


def baca_penghuni():
    return baca_csv(FILE_PENGHUNI)


def penghuni_aktif_di_kamar(id_properti, nomor_kamar):
    penghuni = baca_penghuni()

    for orang in penghuni:
        properti_penghuni = (orang.get("id_properti") or "").strip().upper()
        nomor_penghuni = (orang.get("no_kamar") or "").strip().lower()
        status = (orang.get("status") or "Aktif").strip().lower()

        if (
            properti_penghuni == (id_properti or "").strip().upper()
            and nomor_penghuni == (nomor_kamar or "").strip().lower()
            and status == "aktif"
        ):
            return True

    return False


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


def nomor_dipakai_kamar_lain(daftar_kamar, nomor, id_kamar):
    return any(
        (kamar.get("id_kamar") or "").strip() != (id_kamar or "").strip()
        and (kamar.get("nomor_kamar") or "").strip().lower()
        == (nomor or "").strip().lower()
        for kamar in daftar_kamar
    )


def ubah_kamar_properti(properti):
    id_properti = properti["id_properti"]

    while True:
        semua_kamar = baca_kamar()

        daftar_kamar = [
            kamar for kamar in semua_kamar
            if (kamar.get("id_properti") or "").strip().lower()
            == (id_properti or "").strip().lower()
        ]

        print("\n==================== UBAH KAMAR ====================")
        print(f"Properti: {properti['nama_kos']}")
        print(f"ID Properti: {id_properti}")

        if not daftar_kamar:
            print("[INFO] Belum ada kamar di properti ini.")
            return

        tampilkan_tabel(daftar_kamar)

        nomor_dicari = input(
            "\nNomor kamar yang diubah (Enter untuk kembali): "
        ).strip()

        if not nomor_dicari:
            return

        kamar = next(
            (
                k for k in daftar_kamar
                if (k.get("nomor_kamar") or "").strip().lower()
                == nomor_dicari.lower()
            ),
            None
        )

        if kamar is None:
            print("[GAGAL] Kamar tidak ditemukan. Silakan masukkan ulang.")
            continue

        nomor_lama = kamar["nomor_kamar"]
        kamar_dihuni = penghuni_aktif_di_kamar(id_properti, nomor_lama)

        print("\nTekan Enter jika tidak ingin mengubah data.")

        while True:
            nomor_baru = input(f"Nomor kamar [{nomor_lama}]: ").strip()

            if not nomor_baru:
                nomor_baru = nomor_lama
                break

            if kamar_dihuni and nomor_baru.lower() != nomor_lama.lower():
                print("[GAGAL] Nomor kamar tidak dapat diubah karena masih dihuni.")
                continue

            if nomor_dipakai_kamar_lain(
                daftar_kamar, nomor_baru, kamar["id_kamar"]
            ):
                print("[GAGAL] Nomor kamar sudah digunakan di properti ini.")
                continue

            break

        tipe_baru = input(
            f"Tipe kamar [{kamar['tipe_kamar']}]: "
        ).strip()

        if not tipe_baru:
            tipe_baru = kamar["tipe_kamar"]

        while True:
            harga_input = input(
                f"Harga sewa per bulan [{format_rupiah(kamar['harga_sewa'])}]: "
            ).strip()

            if not harga_input:
                harga_baru = int(kamar["harga_sewa"])
                break

            if harga_input.isdigit() and int(harga_input) > 0:
                harga_baru = int(harga_input)
                break

            print("[GAGAL] Harga harus berupa angka lebih dari 0.")

        perubahan = {}

        if nomor_baru != nomor_lama:
            perubahan["nomor_kamar"] = nomor_baru

        if tipe_baru != kamar["tipe_kamar"]:
            perubahan["tipe_kamar"] = tipe_baru

        if harga_baru != int(kamar["harga_sewa"]):
            perubahan["harga_sewa"] = str(harga_baru)

        if not perubahan:
            print("\nTidak ada perubahan data.")

        else:
            print("\n========== RINCIAN PERUBAHAN ==========")

            for kolom, nilai_baru in perubahan.items():
                print(
                    f"{kolom.replace('_', ' ').title()} : "
                    f"{kamar[kolom]} -> {nilai_baru}"
                )

            while True:
                setuju = input("\nSimpan perubahan? (y/n): ").strip().lower()

                if setuju in ("y", "n"):
                    break

                print("[GAGAL] Masukkan y atau n.")

            if setuju == "y":
                kamar.update(perubahan)

                try:
                    simpan_kamar(semua_kamar)
                    print("[SUKSES] Data kamar berhasil diubah.")
                except (OSError, csv.Error) as error:
                    print(f"[GAGAL] Perubahan tidak tersimpan: {error}")

            else:
                print("Perubahan dibatalkan.")

        while True:
            lagi = input(
                "\nUbah kamar lain di properti ini? (y/n): "
            ).strip().lower()

            if lagi in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if lagi == "n":
            return


def ubah_kamar():
    while True:
        properti = pilih_properti()

        if properti is None:
            return

        ubah_kamar_properti(properti)

        while True:
            pilihan = input("\nPilih properti lain? (y/n): ").strip().lower()

            if pilihan in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if pilihan == "n":
            return


if __name__ == "__main__":
    ubah_kamar()
