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

    tampilkan_tabel_penghuni(data)

    id_penghuni = input("\nMasukkan ID penghuni yang ingin dihapus: ").strip().upper()

    for penghuni in data:
        if penghuni["id_penghuni"] == id_penghuni:

            if penghuni["status"] == "Tidak Aktif":
                print("Penghuni ini sudah tidak aktif.")
                return

            print(f"\nNama penghuni: {penghuni['nama']}")
            print(f"Nomor kamar  : {penghuni['no_kamar']}")

            konfirmasi = input(
                "Yakin ingin menonaktifkan penghuni ini? (y/n): "
            ).strip().lower()

            if konfirmasi != "y":
                print("Proses dibatalkan.")
                return

            tanggal_keluar = input(
                "Tanggal keluar (YYYY-MM-DD): "
            ).strip()

            if not tanggal_valid(tanggal_keluar):
                print("Format tanggal harus YYYY-MM-DD!")
                return

            penghuni["status"] = "Tidak Aktif"
            penghuni["tanggal_keluar"] = tanggal_keluar

            ubah_status_kamar(penghuni["no_kamar"], "Tersedia")
            simpan_penghuni(data)

            print("Penghuni berhasil dinonaktifkan.")
            return

    print("ID penghuni tidak ditemukan!")