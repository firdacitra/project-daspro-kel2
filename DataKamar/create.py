from kamar_data import baca_kamar, simpan_kamar


def buat_id_baru(daftar_kamar):
    if len(daftar_kamar) == 0:
        return 1
    id_terbesar = max(int(kamar["id_kamar"]) for kamar in daftar_kamar)
    return id_terbesar + 1


def nomor_sudah_ada(daftar_kamar, nomor):
    for kamar in daftar_kamar:
        if kamar["nomor_kamar"].lower() == nomor.lower():
            return True
    return False


def tambah_kamar():
    print("\n==================== TAMBAH KAMAR ====================")
    daftar_kamar = baca_kamar()

    while True:
        # nomor kamar: tidak boleh kosong dan tidak boleh sama, ketik "batal" untuk keluar
        while True:
            nomor = input("\nNomor kamar (ketik 'batal' untuk keluar): ").strip()
            if nomor.lower() == "batal":
                print("Tambah kamar dibatalkan.")
                return
            if nomor == "":
                print("[GAGAL] Nomor kamar tidak boleh kosong.")
            elif nomor_sudah_ada(daftar_kamar, nomor):
                print(f"[GAGAL] Kamar {nomor} sudah ada.")
            else:
                break

        # tipe kamar: kosong = Standar
        tipe = input("Tipe kamar (kosongkan = Standar): ").strip()
        if tipe == "":
            tipe = "Standar"

        # harga sewa: harus angka dan lebih dari 0
        while True:
            harga = input("Harga sewa per bulan (Rp): ").strip()
            if harga.isdigit() and int(harga) > 0:
                break
            print("[GAGAL] Harga harus berupa angka lebih dari 0.")

        # simpan
        kamar_baru = {
            "id_kamar": buat_id_baru(daftar_kamar),
            "nomor_kamar": nomor,
            "tipe_kamar": tipe,
            "harga_sewa": int(harga),
            "status_ketersediaan": "Tersedia",
        }
        daftar_kamar.append(kamar_baru)
        simpan_kamar(daftar_kamar)
        print(f"[SUKSES] Kamar {nomor} berhasil ditambahkan.")

        # tanya mau lanjut atau tidak
        while True:
            lagi = input("\nTambah kamar lagi? (y/n): ").strip().lower()
            if lagi in ("y", "n"):
                break
            print("[GAGAL] Ketik y atau n saja.")
        if lagi == "n":
            print("Selesai menambah kamar.")
            return


if __name__ == "__main__":
    tambah_kamar()