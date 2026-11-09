from kamar_data import baca_kamar, simpan_kamar
from read import tampilkan_tabel, format_rupiah

# template tipe kamar beserta harga sewa standarnya
TEMPLATE_KAMAR = [
    ("Standar", 700000),
    ("Premium", 850000),
    ("VIP", 1000000),
    ("VVIP", 2000000),
]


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


def pilih_tipe():
    print("\nPilih tipe kamar:")
    for i in range(len(TEMPLATE_KAMAR)):
        nama, harga = TEMPLATE_KAMAR[i]
        print(f"{i + 1}. {nama} - {format_rupiah(harga)}")
    nomor_lainnya = len(TEMPLATE_KAMAR) + 1
    print(f"{nomor_lainnya}. Lainnya (masukkan tipe dan harga sendiri)")

    while True:
        pilihan = input(f"Pilih (1-{nomor_lainnya}): ").strip()
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(TEMPLATE_KAMAR):
            return TEMPLATE_KAMAR[int(pilihan) - 1][0]
        if pilihan == str(nomor_lainnya):
            while True:
                tipe = input("Masukkan tipe kamar: ").strip()
                if tipe != "":
                    return tipe
                print("[GAGAL] Tipe kamar tidak boleh kosong.")
        print("[GAGAL] Pilihan tidak valid. Silakan pilih lagi.")


def cari_harga_tipe(daftar_kamar, tipe):
    # mengembalikan (nama tipe yang baku, harga). harga None kalau tipenya belum dikenal.
    # 1. cek template dulu
    for nama, harga in TEMPLATE_KAMAR:
        if nama.lower() == tipe.lower():
            return nama, harga
    # 2. cek kamar yang sudah ada (ambil yang paling baru ditambahkan)
    for kamar in reversed(daftar_kamar):
        if kamar["tipe_kamar"].lower() == tipe.lower():
            return kamar["tipe_kamar"], int(kamar["harga_sewa"])
    return tipe, None


def tambah_kamar():
    print("\n==================== TAMBAH KAMAR ====================")
    daftar_kamar = baca_kamar()
    tampilkan_tabel(daftar_kamar)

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

        # tipe kamar: pilih dari template atau ketik sendiri
        tipe = pilih_tipe()
        tipe, harga_default = cari_harga_tipe(daftar_kamar, tipe)

        # harga sewa: kalau tipenya sudah dikenal, harganya terisi otomatis
        while True:
            if harga_default is not None:
                harga = input(f"Harga sewa per bulan [{format_rupiah(harga_default)}] (Enter = pakai harga ini): ").strip()
                if harga == "":
                    harga = harga_default
                    break
            else:
                harga = input("Harga sewa per bulan (Rp): ").strip()

            if str(harga).isdigit() and int(harga) > 0:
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
        tampilkan_tabel(daftar_kamar)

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