from kamar_data import baca_kamar, simpan_kamar
from read import tampilkan_tabel, format_rupiah


def cari_berdasarkan_nomor(daftar_kamar, nomor):
    for kamar in daftar_kamar:
        if kamar["nomor_kamar"].lower() == nomor.lower():
            return kamar
    return None


def nomor_dipakai_kamar_lain(daftar_kamar, nomor, id_kamar):
    for kamar in daftar_kamar:
        if kamar["id_kamar"] != id_kamar and kamar["nomor_kamar"].lower() == nomor.lower():
            return True
    return False


def ubah_kamar():
    print("\n==================== UBAH KAMAR ====================")
    daftar_kamar = baca_kamar()

    if len(daftar_kamar) == 0:
        print("Belum ada data kamar. Tambah kamar dulu.")
        return

    while True:
        tampilkan_tabel(daftar_kamar)

        # pilih kamar yang mau diubah
        nomor_dicari = input("\nNomor kamar yang diubah (ketik 'batal' untuk keluar): ").strip()
        if nomor_dicari.lower() == "batal":
            print("Ubah kamar dibatalkan.")
            return
        kamar = cari_berdasarkan_nomor(daftar_kamar, nomor_dicari)
        if kamar is None:
            print(f"[GAGAL] Kamar {nomor_dicari} tidak ditemukan.")
            continue

        print(f"\nKamar {kamar['nomor_kamar']} dipilih. Kosongkan isian jika tidak ingin mengubahnya.")

        # nomor kamar baru
        while True:
            nomor_baru = input(f"Nomor kamar [{kamar['nomor_kamar']}]: ").strip()
            if nomor_baru == "":
                nomor_baru = kamar["nomor_kamar"]
                break
            if nomor_dipakai_kamar_lain(daftar_kamar, nomor_baru, kamar["id_kamar"]):
                print(f"[GAGAL] Kamar {nomor_baru} sudah ada.")
            else:
                break

        # tipe kamar baru
        tipe_baru = input(f"Tipe kamar [{kamar['tipe_kamar']}]: ").strip()
        if tipe_baru == "":
            tipe_baru = kamar["tipe_kamar"]

        # harga sewa baru
        while True:
            harga_baru = input(f"Harga sewa per bulan [{kamar['harga_sewa']}]: ").strip()
            if harga_baru == "":
                harga_baru = int(kamar["harga_sewa"])
                break
            if harga_baru.isdigit() and int(harga_baru) > 0:
                harga_baru = int(harga_baru)
                break
            print("[GAGAL] Harga harus berupa angka lebih dari 0.")

        # tampilkan apa saja yang berubah
        ada_perubahan = False
        print()
        if nomor_baru != kamar["nomor_kamar"]:
            print(f"Nomor : {kamar['nomor_kamar']} -> {nomor_baru}")
            ada_perubahan = True
        if tipe_baru != kamar["tipe_kamar"]:
            print(f"Tipe  : {kamar['tipe_kamar']} -> {tipe_baru}")
            ada_perubahan = True
        if harga_baru != int(kamar["harga_sewa"]):
            print(f"Harga : {format_rupiah(kamar['harga_sewa'])} -> {format_rupiah(harga_baru)}")
            ada_perubahan = True

        if not ada_perubahan:
            print("Tidak ada perubahan.")
        else:
            # konfirmasi sebelum disimpan
            while True:
                setuju = input("Simpan perubahan? (y/n): ").strip().lower()
                if setuju in ("y", "n"):
                    break
                print("[GAGAL] Ketik y atau n saja.")
            if setuju == "y":
                # kamar adalah isi dari daftar_kamar, jadi mengubahnya = mengubah daftar
                kamar["nomor_kamar"] = nomor_baru
                kamar["tipe_kamar"] = tipe_baru
                kamar["harga_sewa"] = harga_baru
                simpan_kamar(daftar_kamar)
                print("[SUKSES] Data kamar berhasil diubah.")
            else:
                print("Perubahan dibatalkan.")

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nUbah kamar lain? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai mengubah kamar.")
            return


if __name__ == "__main__":
    ubah_kamar()