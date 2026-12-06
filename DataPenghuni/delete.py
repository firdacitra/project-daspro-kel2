
from helper import (
    baca_penghuni,
    simpan_penghuni,
    ubah_status_kamar,
    tanggal_valid,
    tampilkan_tabel_penghuni
)


def hapus_penghuni():
    data = baca_penghuni()

    print("\n========== HAPUS DATA PENGHUNI ==========")

    if not data:
        print("Belum ada data penghuni.")
        return

    # Tampilkan tabel penghuni
    tampilkan_tabel_penghuni(data)

    # Cari berdasarkan ID atau nama
    cari = input(
        "\nMasukkan ID atau nama penghuni yang ingin dihapus: "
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

    # Jika ditemukan lebih dari satu data
    if len(hasil) > 1:
        print("\nDitemukan beberapa data penghuni:")
        tampilkan_tabel_penghuni(hasil)

        id_penghuni = input(
            "\nMasukkan ID penghuni yang ingin dihapus: "
        ).strip().upper()

        penghuni = next(
            (
                p for p in hasil
                if p["id_penghuni"] == id_penghuni
            ),
            None
        )

        if penghuni is None:
            print("ID penghuni tidak sesuai dengan hasil pencarian!")
            return

    else:
        penghuni = hasil[0]

    # Cek status penghuni
    if penghuni["status"] == "Tidak Aktif":
        print("\nPenghuni ini sudah tidak aktif.")
        return

    # Tampilkan data yang akan dinonaktifkan
    print("\n========== DETAIL PENGHUNI ==========")
    print(f"ID Penghuni : {penghuni['id_penghuni']}")
    print(f"Nama        : {penghuni['nama']}")
    print(f"No. HP      : {penghuni['no_hp']}")
    print(f"No. Kamar   : {penghuni['no_kamar']}")
    print(f"Status      : {penghuni['status']}")

    # Konfirmasi penonaktifan
    print("\n----------------------------------------")
    konfirmasi = input(
        "Yakin ingin menghapus/menonaktifkan penghuni ini? (y/n): "
    ).strip().lower()

    if konfirmasi != "y":
        print("\nProses dibatalkan. Data tidak berubah.")
        return

    # Input tanggal keluar
    tanggal_keluar = input(
        "\nTanggal keluar (YYYY-MM-DD): "
    ).strip()

    if not tanggal_valid(tanggal_keluar):
        print("Format tanggal harus YYYY-MM-DD!")
        return

    # Konfirmasi akhir
    print("\n----------------------------------------")
    konfirmasi_akhir = input(
        "Konfirmasi akhir, lanjutkan proses? (y/n): "
    ).strip().lower()

    if konfirmasi_akhir != "y":
        print("\nProses dibatalkan. Data tidak berubah.")
        return

    # Nonaktifkan penghuni
    penghuni["status"] = "Tidak Aktif"
    penghuni["tanggal_keluar"] = tanggal_keluar

    # Ubah status kamar menjadi tersedia
    ubah_status_kamar(penghuni["no_kamar"], "Tersedia")

    # Simpan perubahan
    simpan_penghuni(data)

    print("\nPenghuni berhasil dinonaktifkan!")
    print(f"Nama        : {penghuni['nama']}")
    print(f"ID Penghuni : {penghuni['id_penghuni']}")
    print(f"Status      : Tidak Aktif")
