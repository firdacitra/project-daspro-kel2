
import csv
from pathlib import Path

from kamar_data import baca_kamar, simpan_kamar
from read import tampilkan_tabel, format_rupiah


FOLDER = Path(__file__).resolve().parent
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"


def baca_properti():
    if not FILE_PROPERTI.exists():
        return []

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def tampilkan_daftar_properti(data_properti):
    if not data_properti:
        print("\n[INFO] Belum ada data properti.")
        return

    print("\n==================== DAFTAR PROPERTI ====================")
    print(f"{'ID Properti':<15} | {'Nama Kos':<25}")
    print("-" * 45)

    for properti in data_properti:
        print(
            f"{properti['id_properti']:<15} | "
            f"{properti['nama_kos']:<25}"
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

        if id_properti == "":
            return None

        properti = next(
            (
                p for p in data_properti
                if p["id_properti"].strip().lower() == id_properti.lower()
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan.")


def kamar_masih_dihuni(kamar):
    return kamar["status_ketersediaan"].strip().lower() == "terisi"


def hapus_kamar_properti(properti):
    id_properti = properti["id_properti"]

    while True:
        semua_kamar = baca_kamar()

        # Hanya mengambil kamar dari properti yang dipilih
        daftar_kamar = [
            kamar for kamar in semua_kamar
            if kamar.get("id_properti", "").strip().lower()
            == id_properti.strip().lower()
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

        if nomor_dicari == "":
            print("Kembali ke menu kamar.")
            return

        # Cari kamar hanya dalam properti yang dipilih
        kamar = next(
            (
                k for k in daftar_kamar
                if k["nomor_kamar"].strip().lower()
                == nomor_dicari.strip().lower()
            ),
            None
        )

        if kamar is None:
            print(f"[GAGAL] Kamar {nomor_dicari} tidak ditemukan.")
            continue

        # Kamar yang masih dihuni tidak boleh dihapus
        if kamar_masih_dihuni(kamar):
            print(
                f"[GAGAL] Kamar {kamar['nomor_kamar']} "
                "masih terisi, tidak bisa dihapus."
            )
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

            print("[GAGAL] Ketik y atau n saja.")

        if setuju == "y":
            # Hapus berdasarkan ID kamar agar data properti lain tetap aman
            semua_kamar = [
                k for k in semua_kamar
                if k["id_kamar"] != kamar["id_kamar"]
            ]

            simpan_kamar(semua_kamar)

            print(
                f"[SUKSES] Kamar {kamar['nomor_kamar']} "
                "berhasil dihapus."
            )

        else:
            print("Penghapusan dibatalkan.")

        while True:
            lagi = input(
                "\nHapus kamar lain di properti ini? (y/n): "
            ).strip().lower()

            if lagi in ("y", "n"):
                break

            print("[GAGAL] Ketik y atau n saja.")

        if lagi == "n":
            print("Selesai menghapus kamar.")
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

            print("[GAGAL] Ketik y atau n saja.")

        if pilihan == "n":
            return


if __name__ == "__main__":
    hapus_kamar()
