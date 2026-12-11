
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


def cari_berdasarkan_nomor(daftar_kamar, nomor):
    for kamar in daftar_kamar:
        if kamar["nomor_kamar"].strip().lower() == nomor.strip().lower():
            return kamar

    return None


def nomor_dipakai_kamar_lain(daftar_kamar, nomor, id_kamar):
    for kamar in daftar_kamar:
        if (
            kamar["id_kamar"] != id_kamar
            and kamar["nomor_kamar"].strip().lower() == nomor.strip().lower()
        ):
            return True

    return False


def ubah_kamar_properti(properti):
    id_properti = properti["id_properti"]

    while True:
        # Ambil kamar berdasarkan properti yang dipilih
        semua_kamar = baca_kamar()

        daftar_kamar = [
            kamar for kamar in semua_kamar
            if kamar.get("id_properti", "").strip().lower()
            == id_properti.strip().lower()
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

        if nomor_dicari == "":
            print("Kembali ke menu kamar.")
            return

        kamar = cari_berdasarkan_nomor(daftar_kamar, nomor_dicari)

        if kamar is None:
            print(f"[GAGAL] Kamar {nomor_dicari} tidak ditemukan.")
            continue

        # Nomor kamar baru
        while True:
            nomor_baru = input(
                f"Nomor kamar [{kamar['nomor_kamar']}]: "
            ).strip()

            if nomor_baru == "":
                nomor_baru = kamar["nomor_kamar"]
                break

            if nomor_dipakai_kamar_lain(
                daftar_kamar, nomor_baru, kamar["id_kamar"]
            ):
                print(f"[GAGAL] Kamar {nomor_baru} sudah ada di properti ini.")
            else:
                break

        # Tipe kamar baru
        tipe_baru = input(
            f"Tipe kamar [{kamar['tipe_kamar']}]: "
        ).strip()

        if tipe_baru == "":
            tipe_baru = kamar["tipe_kamar"]

        # Harga sewa baru
        while True:
            harga_baru = input(
                f"Harga sewa per bulan "
                f"[{format_rupiah(kamar['harga_sewa'])}]: "
            ).strip()

            if harga_baru == "":
                harga_baru = int(kamar["harga_sewa"])
                break

            if harga_baru.isdigit() and int(harga_baru) > 0:
                harga_baru = int(harga_baru)
                break

            print("[GAGAL] Harga harus berupa angka lebih dari 0.")

        # Tampilkan perubahan
        ada_perubahan = False

        print("\n========== RINCIAN PERUBAHAN ==========")

        if nomor_baru != kamar["nomor_kamar"]:
            print(f"Nomor : {kamar['nomor_kamar']} -> {nomor_baru}")
            ada_perubahan = True

        if tipe_baru != kamar["tipe_kamar"]:
            print(f"Tipe  : {kamar['tipe_kamar']} -> {tipe_baru}")
            ada_perubahan = True

        if harga_baru != int(kamar["harga_sewa"]):
            print(
                f"Harga : {format_rupiah(kamar['harga_sewa'])} "
                f"-> {format_rupiah(harga_baru)}"
            )
            ada_perubahan = True

        if not ada_perubahan:
            print("Tidak ada perubahan.")

        else:
            while True:
                setuju = input(
                    "\nSimpan perubahan? (y/n): "
                ).strip().lower()

                if setuju in ("y", "n"):
                    break

                print("[GAGAL] Ketik y atau n saja.")

            if setuju == "y":
                kamar["nomor_kamar"] = nomor_baru
                kamar["tipe_kamar"] = tipe_baru
                kamar["harga_sewa"] = harga_baru

                # Simpan semua kamar agar data properti lain tetap aman
                simpan_kamar(semua_kamar)

                print("[SUKSES] Data kamar berhasil diubah.")

            else:
                print("Perubahan dibatalkan.")

        while True:
            lagi = input(
                "\nUbah kamar lain di properti ini? (y/n): "
            ).strip().lower()

            if lagi in ("y", "n"):
                break

            print("[GAGAL] Ketik y atau n saja.")

        if lagi == "n":
            print("Selesai mengubah kamar.")
            return


def ubah_kamar():
    while True:
        properti = pilih_properti()

        if properti is None:
            return

        ubah_kamar_properti(properti)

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
    ubah_kamar()
