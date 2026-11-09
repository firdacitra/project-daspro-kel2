from pembayaran_data import baca_pembayaran, simpan_pembayaran


def buat_id_baru(daftar_pembayaran):
    if len(daftar_pembayaran) == 0:
        return 1
    id_terbesar = max(int(p["id_pembayaran"]) for p in daftar_pembayaran)
    return id_terbesar + 1


def tambah_pembayaran():
    print("\n=================== TAMBAH PEMBAYARAN ===================")
    daftar_pembayaran = baca_pembayaran()

    while True:
        # id kamar: harus angka, ketik 'batal' untuk keluar
        while True:
            id_kamar = input("\nID kamar (ketik 'batal' untuk keluar): ").strip()
            if id_kamar.lower() == "batal":
                print("Tambah pembayaran dibatalkan.")
                return
            if id_kamar.isdigit():
                break
            print("[GAGAL] ID kamar harus berupa angka.")

        # nama penghuni: tidak boleh kosong
        while True:
            nama = input("Nama penghuni: ").strip()
            if nama != "":
                break
            print("[GAGAL] Nama penghuni tidak boleh kosong.")

        # jumlah bayar: harus angka lebih dari 0
        while True:
            jumlah = input("Jumlah bayar (Rp): ").strip()
            if jumlah.isdigit() and int(jumlah) > 0:
                break
            print("[GAGAL] Jumlah harus berupa angka lebih dari 0.")

        # bulan: tidak boleh kosong
        while True:
            bulan = input("Bulan pembayaran: ").strip()
            if bulan != "":
                break
            print("[GAGAL] Bulan tidak boleh kosong.")

        # simpan
        pembayaran_baru = {
            "id_pembayaran": buat_id_baru(daftar_pembayaran),
            "id_kamar": id_kamar,
            "nama_penghuni": nama,
            "jumlah_bayar": int(jumlah),
            "bulan": bulan,
            "status": "Lunas",
        }
        daftar_pembayaran.append(pembayaran_baru)
        simpan_pembayaran(daftar_pembayaran)
        print(f"[SUKSES] Pembayaran kamar {id_kamar} berhasil ditambahkan.")

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nTambah pembayaran lagi? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai menambah pembayaran.")
            return


if __name__ == "__main__":
    tambah_pembayaran()