from pembayaran_data import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel, format_rupiah


def cari_berdasarkan_id(daftar_pembayaran, id_pembayaran):
    for p in daftar_pembayaran:
        if p["id_pembayaran"] == id_pembayaran:
            return p
    return None


def hapus_pembayaran():
    print("\n=================== HAPUS PEMBAYARAN ===================")
    daftar_pembayaran = baca_pembayaran()

    if len(daftar_pembayaran) == 0:
        print("Belum ada data pembayaran. Tambah pembayaran dulu.")
        return

    while True:
        tampilkan_tabel(daftar_pembayaran)

        # pilih pembayaran yang mau dihapus
        id_dicari = input("\nID pembayaran yang dihapus (ketik 'batal' untuk keluar): ").strip()
        if id_dicari.lower() == "batal":
            print("Hapus pembayaran dibatalkan.")
            return
        pembayaran = cari_berdasarkan_id(daftar_pembayaran, id_dicari)
        if pembayaran is None:
            print(f"[GAGAL] Pembayaran dengan ID {id_dicari} tidak ditemukan.")
            continue

        # tampilkan data yang akan dihapus
        print("\nData yang akan dihapus:")
        print(f"ID        : {pembayaran['id_pembayaran']}")
        print(f"ID kamar  : {pembayaran['id_kamar']}")
        print(f"Nama      : {pembayaran['nama_penghuni']}")
        print(f"Jumlah    : {format_rupiah(pembayaran['jumlah_bayar'])}")
        print(f"Bulan     : {pembayaran['bulan']}")
        print(f"Status    : {pembayaran['status']}")

        # konfirmasi sebelum dihapus
        while True:
            setuju = input("\nYakin ingin menghapus data ini? (y/n): ").strip().lower()
            if setuju in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")

        if setuju == "y":
            daftar_pembayaran.remove(pembayaran)
            simpan_pembayaran(daftar_pembayaran)
            print("[SUKSES] Data pembayaran berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")

        # kalau data sudah habis, tidak ada yang bisa dihapus lagi
        if len(daftar_pembayaran) == 0:
            print("\nSemua data pembayaran sudah dihapus.")
            return

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nHapus pembayaran lain? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai menghapus pembayaran.")
            return


if __name__ == "__main__":
    hapus_pembayaran()