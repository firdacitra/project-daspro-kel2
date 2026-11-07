

from kamar_data import baca_kamar, simpan_kamar

def buat_id_baru(daftar_kamar):
    if len(daftar_kamar) == 0:
        return 1
    id_terbesar = max(int(kamar["id_kamar"]) for kamar in daftar_kamar)
    return id_terbesar + 1

def tambah_kamar():
    print("\n===================== TAMBAH KAMAR ========================")
    daftar_kamar = baca_kamar()

    #nomor kamar: tidak boleh kosong dan tidak boleh sama
    nomor = input("Nomor kamar: ").strip()
    if nomor == "":
        print("[GAGAL] Nomor kamar tidak boleh kosong.")
        return
    for kamar in daftar_kamar:
        if kamar["nomor_kamar"].lower() == nomor.lower():
            print(f"[GAGAL] Kamar {nomor} sudah ada.")
            return

    #tipe kamar: kosong = tipe standar
    tipe = input("Tipe kamar (kosongkan = Standar): ").strip()
    if tipe == "":
        tipe = "Standar"

    #harga sewa: tipe angka dan harus >0
    harga = input("Harga sewa per bulan (Rp): ").strip()
    if not harga.isdigit() or int(harga) <= 0:
        print("[GAGAL] Harga harus berupa angka lebih dari 0")
        return

    #simpan
    kamar_baru = {
        "id_kamar": buat_id_baru(daftar_kamar),
        "nomor_kamar": nomor,
        "tipe_kamar": tipe,
        "harga_sewa": int(harga),
        "status_ketersediaan": "Tersedia",
    }
    daftar_kamar.append(kamar_baru)
    simpan_kamar(daftar_kamar)
    print(f"[BERHASIL] Kamar {nomor} berhasil ditambahkan.")

if __name__ == "__main__":
    tambah_kamar()
