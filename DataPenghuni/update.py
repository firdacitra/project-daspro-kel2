
from helper import (
    baca_penghuni,
    simpan_penghuni,
    kamar_tersedia,
    ubah_status_kamar,
    tanggal_valid,
    tampilkan_tabel_penghuni
)


def ubah_penghuni():
    data = baca_penghuni()

    print("\n========== UBAH DATA PENGHUNI ==========")

    if not data:
        print("Belum ada data penghuni.")
        return

    # Tampilkan seluruh data penghuni
    tampilkan_tabel_penghuni(data)

    # Cari berdasarkan ID atau nama
    cari = input(
        "\nMasukkan ID atau nama penghuni yang ingin diubah: "
    ).strip()

    if not cari:
        print("Pencarian tidak boleh kosong!")
        return

    hasil = [
        p for p in data
        if p["id_penghuni"].lower() == cari.lower()
        or cari.lower() in p["nama"].lower()
    ]

    if not hasil:
        print("\nData penghuni tidak ditemukan!")
        return

    # Jika ditemukan lebih dari satu nama
    if len(hasil) > 1:
        print("\nDitemukan beberapa data penghuni:")

        tampilkan_tabel_penghuni(hasil)

        id_penghuni = input(
            "\nMasukkan ID penghuni yang ingin diubah: "
        ).strip().upper()

        penghuni = next(
            (p for p in hasil if p["id_penghuni"] == id_penghuni),
            None
        )

        if penghuni is None:
            print("ID penghuni tidak sesuai dengan hasil pencarian!")
            return

    else:
        penghuni = hasil[0]

    print("\nData ditemukan!")
    print("Kosongkan input jika tidak ingin mengubah data.")

    nama = input(f"Nama [{penghuni['nama']}]: ").strip()
    no_hp = input(f"No. HP [{penghuni['no_hp']}]: ").strip()
    ktp = input(f"No. KTP [{penghuni['ktp']}]: ").strip()

    jk = input(
        f"Jenis kelamin [{penghuni['jenis_kelamin']}]: "
    ).strip().upper()

    alamat = input(
        f"Alamat asal [{penghuni['alamat_asal']}]: "
    ).strip()

    no_kamar = input(
        f"No. kamar [{penghuni['no_kamar']}]: "
    ).strip()

    tanggal_masuk = input(
        f"Tanggal masuk [{penghuni['tanggal_masuk']}]: "
    ).strip()

    status_lama = penghuni["status"]

    status_baru = input(
        f"Status (Aktif/Tidak Aktif) [{status_lama}]: "
    ).strip().lower()

    # Validasi nomor HP
    if no_hp:
        if not no_hp.isdigit():
            print("Nomor HP harus berupa angka!")
            return

        penghuni["no_hp"] = no_hp

    # Validasi KTP
    if ktp:
        if not ktp.isdigit() or len(ktp) != 16:
            print("Nomor KTP harus terdiri dari 16 digit!")
            return

        if any(
            p["ktp"] == ktp
            and p["id_penghuni"] != penghuni["id_penghuni"]
            for p in data
        ):
            print("Nomor KTP sudah digunakan!")
            return

        penghuni["ktp"] = ktp

    # Validasi jenis kelamin
    if jk:
        if jk not in ["L", "P"]:
            print("Jenis kelamin hanya boleh L atau P!")
            return

        penghuni["jenis_kelamin"] = (
            "Laki-laki" if jk == "L" else "Perempuan"
        )

    # Validasi tanggal masuk
    if tanggal_masuk:
        if not tanggal_valid(tanggal_masuk):
            print("Format tanggal harus YYYY-MM-DD!")
            return

        penghuni["tanggal_masuk"] = tanggal_masuk

    if nama:
        penghuni["nama"] = nama

    if alamat:
        penghuni["alamat_asal"] = alamat

    # Validasi status
    if status_baru:
        if status_baru not in ["aktif", "tidak aktif"]:
            print("Status hanya boleh Aktif atau Tidak Aktif!")
            return

        status_baru = (
            "Aktif" if status_baru == "aktif" else "Tidak Aktif"
        )
    else:
        status_baru = status_lama

    kamar_lama = penghuni["no_kamar"]
    kamar_baru = no_kamar if no_kamar else kamar_lama

    # Validasi kamar jika penghuni berstatus aktif
    if status_baru == "Aktif":
        if (
            status_lama != "Aktif"
            or kamar_baru.lower() != kamar_lama.lower()
        ):
            if not kamar_tersedia(kamar_baru):
                print("Kamar baru tidak ditemukan atau tidak tersedia!")
                return

    # Atur tanggal keluar
    if status_baru == "Tidak Aktif":
        tanggal_keluar = input(
            "Tanggal keluar (YYYY-MM-DD): "
        ).strip()

        if not tanggal_valid(tanggal_keluar):
            print("Format tanggal keluar harus YYYY-MM-DD!")
            return

        penghuni["tanggal_keluar"] = tanggal_keluar

    else:
        penghuni["tanggal_keluar"] = ""

    # Perbarui status kamar
    if status_lama == "Aktif":
        if status_baru == "Tidak Aktif":
            ubah_status_kamar(kamar_lama, "Tersedia")

        elif kamar_baru.lower() != kamar_lama.lower():
            ubah_status_kamar(kamar_lama, "Tersedia")
            ubah_status_kamar(kamar_baru, "Terisi")

    elif status_baru == "Aktif":
        ubah_status_kamar(kamar_baru, "Terisi")

    # Simpan perubahan
    penghuni["no_kamar"] = kamar_baru
    penghuni["status"] = status_baru

    simpan_penghuni(data)

    print("\nData penghuni berhasil diperbarui!")
