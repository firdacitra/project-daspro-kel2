from ProfilPenghuni.helper import (
    baca_penghuni,
    simpan_penghuni,
    cari_penghuni
)


def tampilkan_profil(id_penghuni):
    penghuni = cari_penghuni(id_penghuni)

    print("\n" + "=" * 55)
    print("                  PROFIL SAYA")
    print("=" * 55)

    if penghuni is None:
        print("Data profil tidak ditemukan.")
        print("=" * 55)
        return

    print(f"ID Penghuni       : {penghuni['id_penghuni']}")
    print(f"Nama Lengkap      : {penghuni['nama']}")
    print(f"Nomor HP          : {penghuni['no_hp']}")
    print(f"Nomor KTP         : {penghuni['ktp']}")
    print(f"Jenis Kelamin     : {penghuni['jenis_kelamin']}")
    print(f"Alamat Asal       : {penghuni['alamat_asal']}")
    print(f"Nomor Kamar       : {penghuni['no_kamar']}")
    print(f"Tanggal Masuk     : {penghuni['tanggal_masuk']}")
    print(f"Tanggal Keluar    : {penghuni['tanggal_keluar'] or '-'}")
    print(f"Status            : {penghuni['status']}")

    print("=" * 55)


def ubah_nomor_hp(id_penghuni):
    data = baca_penghuni()

    for penghuni in data:
        if penghuni["id_penghuni"].strip().lower() == id_penghuni.strip().lower():

            print("\n========== UBAH NOMOR HP ==========")
            print(f"Nomor HP saat ini : {penghuni['no_hp']}")

            while True:
                no_hp = input("Nomor HP baru     : ").strip()

                if not no_hp:
                    print("Nomor HP tidak boleh kosong!")
                elif not no_hp.isdigit():
                    print("Nomor HP hanya boleh berisi angka!")
                elif len(no_hp) < 10 or len(no_hp) > 15:
                    print("Nomor HP harus terdiri dari 10-15 angka!")
                else:
                    break

            konfirmasi = input(
                "Simpan perubahan nomor HP? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                penghuni["no_hp"] = no_hp

                if simpan_penghuni(data):
                    print("Nomor HP berhasil diperbarui!")

            else:
                print("Perubahan dibatalkan.")

            return

    print("Data penghuni tidak ditemukan.")


def ubah_alamat(id_penghuni):
    data = baca_penghuni()

    for penghuni in data:
        if penghuni["id_penghuni"].strip().lower() == id_penghuni.strip().lower():

            print("\n========== UBAH ALAMAT ASAL ==========")
            print(f"Alamat saat ini : {penghuni['alamat_asal']}")

            while True:
                alamat = input("Alamat baru     : ").strip()

                if not alamat:
                    print("Alamat tidak boleh kosong!")
                else:
                    break

            konfirmasi = input(
                "Simpan perubahan alamat? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                penghuni["alamat_asal"] = alamat

                if simpan_penghuni(data):
                    print("Alamat berhasil diperbarui!")

            else:
                print("Perubahan dibatalkan.")

            return

    print("Data penghuni tidak ditemukan.")


def menu_profil(id_penghuni):
    while True:
        penghuni = cari_penghuni(id_penghuni)

        if penghuni is None:
            print("\nData penghuni tidak ditemukan!")
            return

        if penghuni["status"].strip().lower() != "aktif":
            print("\nAkun penghuni tidak aktif!")
            return

        print("\n" + "=" * 45)
        print("             MENU PROFIL")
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
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk mencoba lagi...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        menu_profil(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")