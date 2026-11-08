from pembayaran_data import baca_pembayaran, simpan_pembayaran
from read import tampilkan_tabel, format_rupiah


def cari_berdasarkan_id(daftar_pembayaran, id_pembayaran):
    for p in daftar_pembayaran:
        if p["id_pembayaran"] == id_pembayaran:
            return p
    return None


def ubah_pembayaran():
    print("\n=================== UBAH PEMBAYARAN ===================")
    daftar_pembayaran = baca_pembayaran()

    if len(daftar_pembayaran) == 0:
        print("Belum ada data pembayaran. Tambah pembayaran dulu.")
        return

    while True:
        tampilkan_tabel(daftar_pembayaran)

        # pilih pembayaran yang mau diubah
        id_dicari = input("\nID pembayaran yang diubah (ketik 'batal' untuk keluar): ").strip()
        if id_dicari.lower() == "batal":
            print("Ubah pembayaran dibatalkan.")
            return
        pembayaran = cari_berdasarkan_id(daftar_pembayaran, id_dicari)
        if pembayaran is None:
            print(f"[GAGAL] Pembayaran dengan ID {id_dicari} tidak ditemukan.")
            continue

        print(f"\nPembayaran ID {pembayaran['id_pembayaran']} dipilih. Kosongkan isian jika tidak ingin mengubahnya.")

        # id kamar baru
        while True:
            kamar_baru = input(f"ID kamar [{pembayaran['id_kamar']}]: ").strip()
            if kamar_baru == "":
                kamar_baru = pembayaran["id_kamar"]
                break
            if kamar_baru.isdigit():
                break
            print("[GAGAL] ID kamar harus berupa angka.")

        # nama penghuni baru
        nama_baru = input(f"Nama penghuni [{pembayaran['nama_penghuni']}]: ").strip()
        if nama_baru == "":
            nama_baru = pembayaran["nama_penghuni"]

        # jumlah bayar baru
        while True:
            jumlah_baru = input(f"Jumlah bayar [{pembayaran['jumlah_bayar']}]: ").strip()
            if jumlah_baru == "":
                jumlah_baru = int(pembayaran["jumlah_bayar"])
                break
            if jumlah_baru.isdigit() and int(jumlah_baru) > 0:
                jumlah_baru = int(jumlah_baru)
                break
            print("[GAGAL] Jumlah harus berupa angka lebih dari 0.")

        # bulan baru
        bulan_baru = input(f"Bulan [{pembayaran['bulan']}]: ").strip()
        if bulan_baru == "":
            bulan_baru = pembayaran["bulan"]

        # status baru
        while True:
            status_baru = input(f"Status (Lunas/Belum Lunas) [{pembayaran['status']}]: ").strip()
            if status_baru == "":
                status_baru = pembayaran["status"]
                break
            if status_baru.lower() == "lunas":
                status_baru = "Lunas"
                break
            if status_baru.lower() == "belum lunas":
                status_baru = "Belum Lunas"
                break
            print("[GAGAL] Status harus Lunas atau Belum Lunas.")

        # tampilkan apa saja yang berubah
        ada_perubahan = False
        print()
        if kamar_baru != pembayaran["id_kamar"]:
            print(f"ID kamar : {pembayaran['id_kamar']} -> {kamar_baru}")
            ada_perubahan = True
        if nama_baru != pembayaran["nama_penghuni"]:
            print(f"Nama     : {pembayaran['nama_penghuni']} -> {nama_baru}")
            ada_perubahan = True
        if jumlah_baru != int(pembayaran["jumlah_bayar"]):
            print(f"Jumlah   : {format_rupiah(pembayaran['jumlah_bayar'])} -> {format_rupiah(jumlah_baru)}")
            ada_perubahan = True
        if bulan_baru != pembayaran["bulan"]:
            print(f"Bulan    : {pembayaran['bulan']} -> {bulan_baru}")
            ada_perubahan = True
        if status_baru != pembayaran["status"]:
            print(f"Status   : {pembayaran['status']} -> {status_baru}")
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
                # pembayaran adalah isi dari daftar_pembayaran, jadi mengubahnya = mengubah daftar
                pembayaran["id_kamar"] = kamar_baru
                pembayaran["nama_penghuni"] = nama_baru
                pembayaran["jumlah_bayar"] = jumlah_baru
                pembayaran["bulan"] = bulan_baru
                pembayaran["status"] = status_baru
                simpan_pembayaran(daftar_pembayaran)
                print("[SUKSES] Data pembayaran berhasil diubah.")
            else:
                print("Perubahan dibatalkan.")

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nUbah pembayaran lain? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai mengubah pembayaran.")
            return


if __name__ == "__main__":
    ubah_pembayaran()