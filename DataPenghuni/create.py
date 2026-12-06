
from helper import (
    baca_penghuni,
    simpan_penghuni,
    generate_id,
    kamar_tersedia,
    ubah_status_kamar,
    tanggal_valid
)


def tampilkan_tabel_penghuni():
    data = baca_penghuni()

    print("\n" + "=" * 100)
    print("                         DAFTAR DATA PENGHUNI")
    print("=" * 100)

    if not data:
        print("Belum ada data penghuni.")
        print("=" * 100)
        return

    print(
        f"{'ID':<10}"
        f"{'NAMA':<22}"
        f"{'NO HP':<16}"
        f"{'NO KTP':<20}"
        f"{'NO KAMAR':<12}"
        f"{'STATUS':<12}"
    )

    print("-" * 100)

    for p in data:
        print(
            f"{p['id_penghuni']:<10}"
            f"{p['nama']:<22}"
            f"{p['no_hp']:<16}"
            f"{p['ktp']:<20}"
            f"{p['no_kamar']:<12}"
            f"{p['status']:<12}"
        )

    print("=" * 100)


def tambah_penghuni():
    while True:
        print("\n========== TAMBAH DATA PENGHUNI ==========")

        # Tampilkan data penghuni yang sudah tersimpan
        tampilkan_tabel_penghuni()

        print("\n--- INPUT DATA PENGHUNI BARU ---")

        nama = input("Nama lengkap       : ").strip()
        no_hp = input("Nomor HP           : ").strip()
        ktp = input("Nomor KTP          : ").strip()
        jenis_kelamin = input("Jenis kelamin (L/P): ").strip().upper()
        alamat_asal = input("Alamat asal        : ").strip()
        no_kamar = input("Nomor kamar        : ").strip()
        tanggal_masuk = input("Tanggal masuk (YYYY-MM-DD): ").strip()

        # Validasi input kosong
        if not all([
            nama, no_hp, ktp, jenis_kelamin,
            alamat_asal, no_kamar, tanggal_masuk
        ]):
            print("\nSemua data wajib diisi!")

        # Validasi nomor HP
        elif not no_hp.isdigit():
            print("\nNomor HP harus berupa angka!")

        # Validasi KTP
        elif not ktp.isdigit() or len(ktp) != 16:
            print("\nNomor KTP harus terdiri dari 16 digit!")

        # Validasi jenis kelamin
        elif jenis_kelamin not in ["L", "P"]:
            print("\nJenis kelamin hanya boleh L atau P!")

        # Validasi tanggal
        elif not tanggal_valid(tanggal_masuk):
            print("\nFormat tanggal salah! Gunakan YYYY-MM-DD.")

        else:
            data = baca_penghuni()

            # Cek KTP duplikat
            if any(p["ktp"] == ktp for p in data):
                print("\nNomor KTP sudah terdaftar!")

            # Cek kamar tersedia
            elif not kamar_tersedia(no_kamar):
                print("\nKamar tidak ditemukan atau tidak tersedia!")

            else:
                id_penghuni = generate_id()

                penghuni_baru = {
                    "id_penghuni": id_penghuni,
                    "nama": nama,
                    "no_hp": no_hp,
                    "ktp": ktp,
                    "jenis_kelamin": (
                        "Laki-laki" if jenis_kelamin == "L"
                        else "Perempuan"
                    ),
                    "alamat_asal": alamat_asal,
                    "no_kamar": no_kamar,
                    "tanggal_masuk": tanggal_masuk,
                    "tanggal_keluar": "",
                    "status": "Aktif"
                }

                # Simpan data penghuni
                data.append(penghuni_baru)
                simpan_penghuni(data)

                # Ubah status kamar menjadi Terisi
                ubah_status_kamar(no_kamar, "Terisi")

                print("\nData penghuni berhasil ditambahkan!")
                print(f"ID Penghuni : {id_penghuni}")
                print(f"Nama        : {nama}")
                print(f"Nomor Kamar : {no_kamar}")

        # Tanya apakah ingin menambahkan data lagi
        print("\n----------------------------------------")
        ulang = input(
            "Apakah ingin menambahkan data lagi? (y/n): "
        ).strip().lower()

        if ulang != "y":
            print("\nKembali ke menu Data Penghuni...")
            break
