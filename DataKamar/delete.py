from kamar_data import baca_kamar, simpan_kamar
from read import tampilkan_tabel, format_rupiah
from update import cari_berdasarkan_nomor


def kamar_masih_dihuni(kamar):
    # untuk sekarang dicek lewat status kamar.
    # nanti kalau fitur penghuni sudah ada, ganti dengan cek ke data penghuni
    return kamar["status_ketersediaan"] == "Terisi"


def hapus_kamar():
    print("\n==================== HAPUS KAMAR ====================")
    daftar_kamar = baca_kamar()

    if len(daftar_kamar) == 0:
        print("Belum ada data kamar.")
        return

    while True:
        tampilkan_tabel(daftar_kamar)
        # Pilih kamar yang mau dihapus
        nomor_dicari = input(
            "\nNomor kamar yang dihapus (tekan Enter untuk kembali): "
        ).strip()
        if nomor_dicari == "":
            print("Kembali ke menu kamar.")
            return
        kamar = cari_berdasarkan_nomor(daftar_kamar, nomor_dicari)
        if kamar is None:
            print(f"[GAGAL] Kamar {nomor_dicari} tidak ditemukan.")
            continue

        # aturan: kamar yang masih dihuni tidak boleh dihapus
        if kamar_masih_dihuni(kamar):
            print(f"[GAGAL] Kamar {kamar['nomor_kamar']} masih terisi, tidak bisa dihapus.")
            continue

        # konfirmasi sebelum dihapus
        print(f"\nKamar yang akan dihapus: {kamar['nomor_kamar']} "
            f"({kamar['tipe_kamar']}, {format_rupiah(int(kamar['harga_sewa']))})")
        while True:
            setuju = input("Yakin hapus kamar ini? Data tidak bisa dikembalikan (y/n): ").strip().lower()
            if setuju in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")

        if setuju == "y":
            daftar_kamar.remove(kamar)
            simpan_kamar(daftar_kamar)
            print(f"[SUKSES] Kamar {kamar['nomor_kamar']} berhasil dihapus.")
            if len(daftar_kamar) == 0:
                print("Semua kamar sudah dihapus.")
                return
        else:
            print("Penghapusan dibatalkan.")

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nHapus kamar lain? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai menghapus kamar.")
            return


if __name__ == "__main__":
    hapus_kamar()