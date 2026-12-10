
from datetime import datetime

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

    tampilkan_tabel_penghuni(data)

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

    # Salin data lama agar tidak berubah sebelum validasi selesai
    perubahan = penghuni.copy()

    # Input nama
    while True:
        nama = input(f"Nama [{penghuni['nama']}]: ").strip()

        if not nama or nama:
            perubahan["nama"] = nama if nama else penghuni["nama"]
            break

    # Input nomor HP
    while True:
        no_hp = input(f"No. HP [{penghuni['no_hp']}]: ").strip()

        if not no_hp:
            perubahan["no_hp"] = penghuni["no_hp"]
            break
        elif not no_hp.isdigit():
            print("Nomor HP harus berupa angka!")
        elif len(no_hp) > 15:
            print("Nomor HP maksimal 15 digit!")
        else:
            perubahan["no_hp"] = no_hp
            break

    # Input nomor KTP
    while True:
        ktp = input(f"No. KTP [{penghuni['ktp']}]: ").strip()

        if not ktp:
            perubahan["ktp"] = penghuni["ktp"]
            break
        elif not ktp.isdigit() or len(ktp) != 16:
            print("Nomor KTP harus terdiri dari 16 digit!")
        elif any(
            p["ktp"] == ktp
            and p["id_penghuni"] != penghuni["id_penghuni"]
            for p in data
        ):
            print("Nomor KTP sudah digunakan!")
        else:
            perubahan["ktp"] = ktp
            break

    # Input jenis kelamin
    while True:
        jk = input(
            f"Jenis kelamin [{penghuni['jenis_kelamin']}] (L/P): "
        ).strip().upper()

        if not jk:
            perubahan["jenis_kelamin"] = penghuni["jenis_kelamin"]
            break
        elif jk not in ["L", "P"]:
            print("Jenis kelamin hanya boleh L atau P!")
        else:
            perubahan["jenis_kelamin"] = (
                "Laki-laki" if jk == "L" else "Perempuan"
            )
            break

    # Input alamat
    while True:
        alamat = input(
            f"Alamat asal [{penghuni['alamat_asal']}]: "
        ).strip()

        if alamat:
            perubahan["alamat_asal"] = alamat
            break
        else:
            perubahan["alamat_asal"] = penghuni["alamat_asal"]
            break

    # Input tanggal masuk
    while True:
        tanggal_masuk = input(
            f"Tanggal masuk [{penghuni['tanggal_masuk']}]: "
        ).strip()

        if not tanggal_masuk:
            perubahan["tanggal_masuk"] = penghuni["tanggal_masuk"]
            break
        elif not tanggal_valid(tanggal_masuk):
            print("Format tanggal masuk harus YYYY-MM-DD!")
        else:
            perubahan["tanggal_masuk"] = tanggal_masuk
            break

    # Input status
    while True:
        status = input(
            f"Status (Aktif/Tidak Aktif) [{penghuni['status']}]: "
        ).strip().lower()

        if not status:
            perubahan["status"] = penghuni["status"]
            break
        elif status not in ["aktif", "tidak aktif"]:
            print("Status hanya boleh Aktif atau Tidak Aktif!")
        else:
            perubahan["status"] = (
                "Aktif" if status == "aktif" else "Tidak Aktif"
            )
            break

    status_lama = penghuni["status"]
    status_baru = perubahan["status"]

    # Input nomor kamar jika status aktif
    kamar_lama = penghuni["no_kamar"]

    if status_baru == "Aktif":
        while True:
            no_kamar = input(
                f"No. kamar [{kamar_lama}]: "
            ).strip()

            kamar_baru = no_kamar if no_kamar else kamar_lama

            # Jika kamar tidak berubah dan penghuni masih aktif
            if (
                status_lama == "Aktif"
                and kamar_baru.lower() == kamar_lama.lower()
            ):
                perubahan["no_kamar"] = kamar_baru
                break

            if not kamar_tersedia(kamar_baru):
                print("Kamar tidak ditemukan atau tidak tersedia!")
                continue

            perubahan["no_kamar"] = kamar_baru
            break
    else:
        perubahan["no_kamar"] = kamar_lama

    # Input dan validasi tanggal keluar
    if status_baru == "Tidak Aktif":
        while True:
            tanggal_keluar = input(
                f"Tanggal keluar [{penghuni['tanggal_keluar']}]: "
            ).strip()

            if not tanggal_keluar:
                tanggal_keluar = penghuni["tanggal_keluar"]

            if not tanggal_keluar:
                print("Tanggal keluar wajib diisi!")
                continue

            if not tanggal_valid(tanggal_keluar):
                print("Format tanggal keluar harus YYYY-MM-DD!")
                continue

            masuk = datetime.strptime(
                perubahan["tanggal_masuk"], "%Y-%m-%d"
            ).date()

            keluar = datetime.strptime(
                tanggal_keluar, "%Y-%m-%d"
            ).date()

            if keluar <= masuk:
                print(
                    "Tanggal keluar harus lebih besar "
                    "dari tanggal masuk!"
                )
                continue

            perubahan["tanggal_keluar"] = tanggal_keluar
            break
    else:
        perubahan["tanggal_keluar"] = ""

    # Simpan perubahan setelah semua validasi berhasil
    penghuni.update(perubahan)

    # Perbarui status kamar
    kamar_baru = perubahan["no_kamar"]

    if status_lama == "Aktif":
        if status_baru == "Tidak Aktif":
            ubah_status_kamar(kamar_lama, "Tersedia")

        elif kamar_baru.lower() != kamar_lama.lower():
            ubah_status_kamar(kamar_lama, "Tersedia")
            ubah_status_kamar(kamar_baru, "Terisi")

    elif status_baru == "Aktif":
        ubah_status_kamar(kamar_baru, "Terisi")

    simpan_penghuni(data)

    print("\nData penghuni berhasil diperbarui!")


if __name__ == "__main__":
    ubah_penghuni()
