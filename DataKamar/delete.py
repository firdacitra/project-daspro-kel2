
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


def cek_penghuni_kamar(id_properti, nomor_kamar):
    if not FILE_PENGHUNI.exists():
        return False, ""

    try:
        with open(
            FILE_PENGHUNI, "r", newline="", encoding="utf-8-sig"
        ) as file:
            reader = csv.DictReader(file)

            kolom = reader.fieldnames or []

            if "id_properti" not in kolom or "no_kamar" not in kolom:
                return True, (
                    "Kolom id_properti atau no_kamar tidak ditemukan "
                    "di data penghuni. Periksa struktur CSV terlebih dahulu."
                )

            for penghuni in reader:
                id_penghuni = (penghuni.get("id_properti") or "").strip().upper()
                kamar_penghuni = (penghuni.get("no_kamar") or "").strip().lower()
                status = (penghuni.get("status") or "Aktif").strip().lower()

                if (
                    id_penghuni == (id_properti or "").strip().upper()
                    and kamar_penghuni == (nomor_kamar or "").strip().lower()
                    and status == "aktif"
                ):
                    return True, (
                        f"Kamar masih digunakan penghuni "
                        f"{penghuni.get('nama') or 'Tidak diketahui'}."
                    )

    except (OSError, csv.Error) as error:
        return True, f"Gagal membaca data penghuni: {error}"

    return False, ""


def kamar_masih_dihuni(kamar):
    status = (kamar.get("status_ketersediaan") or "").strip().lower()

    if status == "terisi":
        return True, "Status kamar masih Terisi."

    if status != "tersedia":
        return True, (
            "Status kamar tidak valid. Pastikan statusnya Tersedia atau Terisi."
        )

    ada_penghuni, pesan = cek_penghuni_kamar(
        kamar.get("id_properti") or "",
        kamar.get("nomor_kamar") or ""
    )

    return ada_penghuni, pesan


def hapus_kamar_properti(properti):
    id_properti = properti["id_properti"]

    while True:
        semua_kamar = baca_kamar()

        daftar_kamar = [
            kamar for kamar in semua_kamar
            if (kamar.get("id_properti") or "").strip().lower()
            == (id_properti or "").strip().lower()
        ]

        print("\n==================== HAPUS KAMAR ====================")
        print(f"Properti: {properti['nama_kos']}")
        print(f"ID Properti: {id_properti}")

        if not daftar_kamar:
            print("[INFO] Belum ada kamar di properti ini.")
            return

        tampilkan_tabel(daftar_kamar)

        nomor_dicari = input(
            "\nNomor kamar yang dihapus (Enter untuk kembali): "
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

        masih_dihuni, alasan = kamar_masih_dihuni(kamar)

        if masih_dihuni:
            print("\n[GAGAL] Kamar tidak dapat dihapus.")
            print(f"Alasan: {alasan}")
            continue

        print("\n========== DETAIL KAMAR ==========")
        print(f"ID Kamar     : {kamar['id_kamar']}")
        print(f"Nomor Kamar  : {kamar['nomor_kamar']}")
        print(f"Tipe Kamar   : {kamar['tipe_kamar']}")
        print(f"Harga Sewa   : {format_rupiah(kamar['harga_sewa'])}")
        print(f"Status       : {kamar['status_ketersediaan']}")

        while True:
            setuju = input(
                "\nYakin hapus kamar ini? "
                "Data tidak bisa dikembalikan (y/n): "
            ).strip().lower()

            if setuju in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if setuju == "y":
            semua_kamar = [
                k for k in semua_kamar
                if (k.get("id_kamar") or "").strip()
                != (kamar.get("id_kamar") or "").strip()
            ]

            try:
                simpan_kamar(semua_kamar)
                print(
                    f"\n[SUKSES] Kamar {kamar['nomor_kamar']} "
                    "berhasil dihapus."
                )
            except (OSError, csv.Error) as error:
                print(f"\n[GAGAL] Data kamar tidak berhasil dihapus: {error}")

        else:
            print("\nPenghapusan dibatalkan.")

        while True:
            lagi = input(
                "\nHapus kamar lain di properti ini? (y/n): "
            ).strip().lower()

            if lagi in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if lagi == "n":
            return


def hapus_kamar():
    while True:
        properti = pilih_properti()

        if properti is None:
            return

        hapus_kamar_properti(properti)

        while True:
            pilihan = input(
                "\nPilih properti lain? (y/n): "
            ).strip().lower()

            if pilihan in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if pilihan == "n":
            return


if __name__ == "__main__":
    hapus_kamar()
