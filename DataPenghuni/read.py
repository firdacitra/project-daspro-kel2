from helper import baca_penghuni, tampilkan_tabel_penghuni


def tampilkan_penghuni():
    data = baca_penghuni()
    print("\n========== DATA PENGHUNI ==========")
    print("1. Semua Penghuni")
    print("2. Penghuni Aktif")
    print("3. Penghuni Tidak Aktif")
    print("0. Kembali")

    pilihan = input("\nPilih filter data: ").strip()

    if pilihan == "1":
        hasil = data
        judul = "SEMUA DATA PENGHUNI"

    elif pilihan == "2":
        hasil = [
            p for p in data
            if p["status"].lower() == "aktif"
        ]
        judul = "DATA PENGHUNI AKTIF"

    elif pilihan == "3":
        hasil = [
            p for p in data
            if p["status"].lower() == "tidak aktif"
        ]
        judul = "DATA PENGHUNI TIDAK AKTIF"

    elif pilihan == "0":
        print("\nKembali ke menu Data Penghuni...")
        return

    else:
        print("\nPilihan tidak valid!")
        return

    print(f"\n========== {judul} ==========")

    if not hasil:
        print("Data penghuni tidak ditemukan.")
        return

    tampilkan_tabel_penghuni(hasil)
    print(f"\nJumlah data: {len(hasil)}")