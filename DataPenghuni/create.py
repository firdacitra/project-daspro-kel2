from datetime import datetime
from helper import (
    baca_penghuni,
    simpan_penghuni,
    baca_kamar,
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
            f"{p['nama'][:20]:<22}"
            f"{p['no_hp']:<16}"
            f"{p['ktp']:<20}"
            f"{p['no_kamar']:<12}"
            f"{p['status']:<12}"
        )

    print("=" * 100)
    print(f"Total penghuni: {len(data)}")


def tampilkan_tabel_kamar():
    data = baca_kamar()

    print("\n" + "=" * 85)
    print("                         DAFTAR DATA KAMAR")
    print("=" * 85)

    if not data:
        print("Belum ada data kamar.")
        print("=" * 85)
        return False

    print(
        f"{'ID KAMAR':<12}"
        f"{'NO KAMAR':<15}"
        f"{'TIPE KAMAR':<18}"
        f"{'HARGA SEWA':<18}"
        f"{'STATUS':<15}"
    )

    print("-" * 85)

    for kamar in data:
        print(
            f"{kamar['id_kamar']:<12}"
            f"{kamar['nomor_kamar']:<15}"
            f"{kamar['tipe_kamar']:<18}"
            f"{kamar['harga_sewa']:<18}"
            f"{kamar['status_ketersediaan']:<15}"
        )

    print("=" * 85)

    tersedia = sum(
        1 for kamar in data
        if kamar["status_ketersediaan"].strip().lower() == "tersedia"
    )

    print(f"Total kamar: {len(data)}")
    print(f"Kamar tersedia: {tersedia}")
    print(f"Kamar terisi: {len(data) - tersedia}")

    return True


def tambah_penghuni():
    while True:
        print("\n========== TAMBAH DATA PENGHUNI ==========")

        tampilkan_tabel_penghuni()

        if not tampilkan_tabel_kamar():
            print("\nSilakan tambahkan data kamar terlebih dahulu.")
            return

        print("\n--- INPUT DATA PENGHUNI BARU ---")

        # Input nama
        while True:
            nama = input("Nama lengkap       : ").strip()

            if nama:
                break

            print("Nama lengkap wajib diisi!")

        # Input nomor HP
        while True:
            no_hp = input("Nomor HP           : ").strip()

            if not no_hp.isdigit():
                print("Nomor HP harus berupa angka!")
            elif len(no_hp) > 15:
                print("Nomor HP maksimal 15 digit!")
            elif not no_hp:
                print("Nomor HP wajib diisi!")
            else:
                break

        # Input nomor KTP
        while True:
            ktp = input("Nomor KTP          : ").strip()

            if not ktp:
                print("Nomor KTP wajib diisi!")
            elif not ktp.isdigit() or len(ktp) != 16:
                print("Nomor KTP harus terdiri dari 16 digit!")
            elif any(p["ktp"] == ktp for p in baca_penghuni()):
                print("Nomor KTP sudah terdaftar!")
            else:
                break

        # Input jenis kelamin
        while True:
            jenis_kelamin = input(
                "Jenis kelamin (L/P): "
            ).strip().upper()

            if jenis_kelamin in ["L", "P"]:
                break

            print("Jenis kelamin hanya boleh L atau P!")

        # Input alamat
        while True:
            alamat_asal = input("Alamat asal        : ").strip()

            if alamat_asal:
                break

            print("Alamat asal wajib diisi!")

        # Input nomor kamar
        while True:
            no_kamar = input("Nomor kamar        : ").strip()

            if not no_kamar:
                print("Nomor kamar wajib diisi!")
            elif not kamar_tersedia(no_kamar):
                print("Kamar tidak ditemukan atau tidak tersedia!")
                tampilkan_tabel_kamar()
            else:
                break

        # Input tanggal masuk
        while True:
            tanggal_masuk = input(
                "Tanggal masuk (YYYY-MM-DD): "
            ).strip()

            if not tanggal_masuk:
                print("Tanggal masuk wajib diisi!")
            elif not tanggal_valid(tanggal_masuk):
                print("Format tanggal salah! Gunakan YYYY-MM-DD.")
            elif datetime.strptime(
                tanggal_masuk, "%Y-%m-%d"
            ).date() < datetime.today().date():
                print("Tanggal masuk tidak boleh sebelum hari ini!")
            else:
                break

        # Simpan data setelah seluruh input valid
        data = baca_penghuni()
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

        data.append(penghuni_baru)
        simpan_penghuni(data)

        ubah_status_kamar(no_kamar, "Terisi")

        print("\nData penghuni berhasil ditambahkan!")
        print(f"ID Penghuni : {id_penghuni}")
        print(f"Nama        : {nama}")
        print(f"Nomor Kamar : {no_kamar}")

        print("\n----------------------------------------")

        ulang = input(
            "Apakah ingin menambahkan data lagi? (y/n): "
        ).strip().lower()

        if ulang != "y":
            print("\nKembali ke menu Data Penghuni...")
            break


if __name__ == "__main__":
    tambah_penghuni()
