from getpass import getpass

from helper import (
    baca_users,
    simpan_users,
    cari_penghuni,
    username_tersedia,
    id_sudah_memiliki_akun,
    hash_password
)


def registrasi_penghuni():
    while True:
        print("\n================================")
        print("       REGISTRASI PENGHUNI")
        print("================================")

        id_penghuni = input("ID Penghuni (0 untuk kembali) : ").strip()

        if id_penghuni == "0":
            return

        if not id_penghuni:
            print("ID penghuni tidak boleh kosong!")
            continue

        # Memeriksa ID penghuni
        penghuni = cari_penghuni(id_penghuni)

        if penghuni is None:
            print("ID penghuni tidak ditemukan.")
            ulang = input("Coba lagi? (y/n): ").lower().strip()
            if ulang != "y":
                return
            continue

        # Memeriksa status penghuni
        if (penghuni.get("status") or "").strip().lower() != "aktif":
            print("Registrasi hanya dapat dilakukan oleh penghuni aktif.")
            return

        # Memeriksa apakah ID sudah memiliki akun
        if id_sudah_memiliki_akun(id_penghuni):
            print("ID penghuni ini sudah memiliki akun.")
            return

        # Verifikasi nomor HP
        no_hp = input("Nomor HP terdaftar (0 untuk kembali) : ").strip()

        if no_hp == "0":
            return

        if no_hp != (penghuni.get("no_hp") or "").strip():
            print("Nomor HP tidak sesuai dengan data penghuni.")

            ulang = input("Coba lagi? (y/n): ").lower().strip()
            if ulang != "y":
                return
            continue

        print("\nVerifikasi berhasil!")
        print("Silakan buat akun.")

        # Membuat username
        while True:
            username = input("Username (0 untuk kembali) : ").strip()

            if username == "0":
                return

            if not username:
                print("Username tidak boleh kosong.")
            elif not username_tersedia(username):
                print("Username sudah digunakan.")
            else:
                break

        # Membuat password
        while True:
            password = getpass("Password (0 untuk kembali) : ")

            if password == "0":
                return

            if len(password) < 6:
                print("Password minimal 6 karakter.")
                continue

            konfirmasi = getpass("Konfirmasi Password (0 untuk kembali) : ")

            if konfirmasi == "0":
                return

            if password != konfirmasi:
                print("Password tidak sama. Silakan ulangi.")
            else:
                break

        # Menyimpan akun
        data_users = baca_users()

        akun_baru = {
            "username": username,
            "password": hash_password(password),
            "role": "penghuni",
            "id_penghuni": (penghuni.get("id_penghuni") or "").strip()
        }

        data_users.append(akun_baru)
        simpan_users(data_users)

        print("\n================================")
        print("REGISTRASI BERHASIL!")
        print("================================")
        print(f"Username : {username}")
        print("Silakan login menggunakan akun yang telah dibuat.")

        return


if __name__ == "__main__":
    registrasi_penghuni()
