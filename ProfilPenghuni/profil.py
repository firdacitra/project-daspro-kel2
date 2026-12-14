
# PROFIL PENGHUNI

# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

from ProfilPenghuni.helper import (
    baca_penghuni,
    simpan_penghuni,
    cari_penghuni
)


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()

        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        else:
            print("[GAGAL] Masukkan y atau n.")


def tampilkan_profil(id_penghuni):
    penghuni = cari_penghuni(id_penghuni)

    print("\n" + "=" * 55)
    print("                  PROFIL SAYA")
    print("=" * 55)

    if penghuni is None:
        print("Data profil tidak ditemukan.")
        print("=" * 55)
        return

    print(f"ID Penghuni       : {penghuni.get('id_penghuni', '-')}")
    print(f"Nama Lengkap      : {penghuni.get('nama', '-')}")
    print(f"Nomor HP          : {penghuni.get('no_hp', '-')}")
    print(f"Nomor KTP         : {penghuni.get('ktp', '-')}")
    print(f"Jenis Kelamin     : {penghuni.get('jenis_kelamin', '-')}")
    print(f"Alamat Asal       : {penghuni.get('alamat_asal', '-')}")
    print(f"ID Properti       : {penghuni.get('id_properti', '-')}")
    print(f"Nomor Kamar       : {penghuni.get('no_kamar', '-')}")
    print(f"Tanggal Masuk     : {penghuni.get('tanggal_masuk', '-')}")
    print(f"Tanggal Keluar    : {penghuni.get('tanggal_keluar') or '-'}")
    print(f"Status            : {penghuni.get('status', '-')}")
    print("=" * 55)



def ubah_nomor_hp(id_penghuni):
    data = baca_penghuni()

    penghuni = next(
        (
            p for p in data
            if p.get("id_penghuni", "").strip().lower()
            == str(id_penghuni).strip().lower()
        ),
        None
    )

    if penghuni is None:
        print("[GAGAL] Data penghuni tidak ditemukan.")
        return

    print("\n========== UBAH NOMOR HP ==========")
    print(f"Nomor HP saat ini : {penghuni.get('no_hp', '-')}")
    print("Ketik 0 untuk kembali ke menu profil.")

    while True:
        no_hp = input("Nomor HP baru     : ").strip()

        if no_hp == "0":
            print("[INFO] Kembali ke menu profil.")
            return

        if not no_hp:
            print("[GAGAL] Nomor HP tidak boleh kosong.")
        elif not no_hp.isdigit():
            print("[GAGAL] Nomor HP hanya boleh berisi angka.")
        elif not 11 <= len(no_hp) <= 13:
            print("[GAGAL] Nomor HP harus terdiri dari 11–13 digit.")
        elif no_hp == penghuni.get("no_hp", ""):
            print("[INFO] Nomor HP sama dengan data sebelumnya.")
            return
        else:
            break

    if konfirmasi("Simpan perubahan nomor HP? (y/n): "):
        penghuni["no_hp"] = no_hp

        if simpan_penghuni(data):
            print("[SUKSES] Nomor HP berhasil diperbarui.")
    else:
        print("[INFO] Perubahan nomor HP dibatalkan.")


def ubah_alamat(id_penghuni):
    data = baca_penghuni()

    penghuni = next(
        (
            p for p in data
            if p.get("id_penghuni", "").strip().lower()
            == str(id_penghuni).strip().lower()
        ),
        None
    )

    if penghuni is None:
        print("[GAGAL] Data penghuni tidak ditemukan.")
        return

    print("\n========== UBAH ALAMAT ASAL ==========")
    print(f"Alamat saat ini : {penghuni.get('alamat_asal', '-')}")
    print("Ketik 0 untuk kembali ke menu profil.")

    while True:
        alamat = input("Alamat baru     : ").strip()

        if alamat == "0":
            print("[INFO] Kembali ke menu profil.")
            return

        if not alamat:
            print("[GAGAL] Alamat tidak boleh kosong.")
        elif alamat == penghuni.get("alamat_asal", ""):
            print("[INFO] Alamat sama dengan data sebelumnya.")
            return
        else:
            break

    if konfirmasi("Simpan perubahan alamat? (y/n): "):
        penghuni["alamat_asal"] = alamat

        if simpan_penghuni(data):
            print("[SUKSES] Alamat berhasil diperbarui.")
    else:
        print("[INFO] Perubahan alamat dibatalkan.")


def menu_profil(id_penghuni):
    cek_akses("penghuni")
    while True:
        penghuni = cari_penghuni(id_penghuni)

        if penghuni is None:
            print("\nData penghuni tidak ditemukan!")
            return

        if penghuni.get("status", "").strip().lower() != "aktif":
            print("\nAkun penghuni tidak aktif!")
            return

        print("\n" + "=" * 45)
        print("                 MENU PROFIL")
        print("=" * 45)
        print("1. Lihat Profil")
        print("2. Ubah Nomor HP")
        print("3. Ubah Alamat Asal")
        print("0. Kembali")
        print("=" * 45)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_profil(id_penghuni)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "2":
            ubah_nomor_hp(id_penghuni)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "3":
            ubah_alamat(id_penghuni)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan menu tidak valid.")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        menu_profil(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
