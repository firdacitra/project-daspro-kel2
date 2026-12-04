from helper import (
    baca_penghuni,
    simpan_penghuni,
    generate_id,
    kamar_tersedia,
    ubah_status_kamar,
    tanggal_valid
)


def tambah_penghuni():
    print("\n========== TAMBAH DATA PENGHUNI ==========")

    nama = input("Nama lengkap       : ").strip()
    no_hp = input("Nomor HP           : ").strip()
    ktp = input("Nomor KTP          : ").strip()
    jenis_kelamin = input("Jenis kelamin (L/P): ").strip().upper()
    alamat_asal = input("Alamat asal        : ").strip()
    no_kamar = input("Nomor kamar        : ").strip()
    tanggal_masuk = input("Tanggal masuk (YYYY-MM-DD): ").strip()

    if not all([nama, no_hp, ktp, jenis_kelamin, alamat_asal, no_kamar, tanggal_masuk]):
        print("Semua data wajib diisi!")
        return

    if not no_hp.isdigit():
        print("Nomor HP harus berupa angka!")
        return

    if not ktp.isdigit() or len(ktp) != 16:
        print("Nomor KTP harus terdiri dari 16 digit!")
        return

    if jenis_kelamin not in ["L", "P"]:
        print("Jenis kelamin hanya boleh L atau P!")
        return

    if not tanggal_valid(tanggal_masuk):
        print("Format tanggal salah! Gunakan YYYY-MM-DD.")
        return

    data = baca_penghuni()

    if any(p["ktp"] == ktp for p in data):
        print("Nomor KTP sudah terdaftar!")
        return

    if not kamar_tersedia(no_kamar):
        print("Kamar tidak ditemukan atau tidak tersedia!")
        return

    id_penghuni = generate_id()

    penghuni_baru = {
        "id_penghuni": id_penghuni,
        "nama": nama,
        "no_hp": no_hp,
        "ktp": ktp,
        "jenis_kelamin": "Laki-laki" if jenis_kelamin == "L" else "Perempuan",
        "alamat_asal": alamat_asal,
        "no_kamar": no_kamar,
        "tanggal_masuk": tanggal_masuk,
        "tanggal_keluar": "",
        "status": "Aktif"
    }

    data.append(penghuni_baru)
    simpan_penghuni(data)
    ubah_status_kamar(no_kamar, "Terisi")

    print(f"\nPenghuni berhasil ditambahkan!")
    print(f"ID Penghuni: {id_penghuni}")