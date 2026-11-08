from kamar_data import baca_kamar

def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")

def tampilkan_tabel(daftar_kamar):
    if len(daftar_kamar) == 0:
        print("\n[INFO] Belum ada data kamar.")
        return

    judul = ["ID", "Nomor Kamar", "Tipe Kamar", "Harga Sewa", "Status Ketersediaan"]
    baris = []
    for kamar in daftar_kamar:
        baris.append([
            kamar["id_kamar"],
            kamar["nomor_kamar"],
            kamar["tipe_kamar"],
            format_rupiah(int(kamar["harga_sewa"])),
            kamar["status_ketersediaan"]
        ])

    #lebar tiap kolom ditentukan oleh panjang teks terpanjang di setiap kolom
    lebar = [len(teks) for teks in judul]
    for isi_baris in baris:
        for i in range(len(judul)):
            if len(str(isi_baris[i])) > lebar[i]:
                lebar[i] = len(str(isi_baris[i]))

    print()
    print(" | ".join(judul[i].ljust(lebar[i]) for i in range(len(judul))))
    print("-+-".join("-" * lebar[i] for i in range(len(judul))))
    for isi_baris in baris:
        print(" | ".join(str(isi_baris[i]).ljust(lebar[i]) for i in range(len(judul))))

def tampilkan_ringkasan(daftar_kamar):
    total = len(daftar_kamar)
    tersedia = 0
    for kamar in daftar_kamar:
        if kamar["status_ketersediaan"].lower() == "tersedia":
            tersedia += 1
    terisi = total - tersedia
    print(f"\nTotal kamar: {total} | Tersedia: {tersedia} | Terisi: {terisi}")

def cari_kamar():
    print("\n==================== CARI KAMAR ====================")
    while True:
        kata = input("Masukkan nomor kamar yang dicari (atau ketik '0' untuk kembali): ").strip().lower()
        if kata == "0":
            lihat_kamar()
        elif kata == "":
            print("[GAGAL] Nomor kamar tidak boleh kosong.")
            continue
        hasil = [k for k in baca_kamar() if kata in k["nomor_kamar"].lower()]
        tampilkan_tabel(hasil)

def lihat_kamar():
    print("\n==================== DAFTAR KAMAR ====================")
    print("1. Semua kamar")
    print("2. Kamar tersedia")
    print("3. Kamar terisi")
    print("4. Cari kamar berdasarkan nomor")
    print("0. Kembali ke menu utama")
    pilihan = input("Pilih opsi (0-4): ").strip()

    daftar_kamar = baca_kamar()

    if pilihan == "1":
        tampilkan_tabel(daftar_kamar)
        if len(daftar_kamar) > 0:
            tampilkan_ringkasan(daftar_kamar)
            print("\nApakah ingin kembali ke menu? (y/n)")
            if input().strip().lower() == "y":
                lihat_kamar()
    elif pilihan == "2":
        hasil = [k for k in daftar_kamar if k["status_ketersediaan"].lower() == "tersedia"]
        tampilkan_tabel(hasil)
        print("\nApakah ingin kembali ke menu? (y/n)")
        if input().strip().lower() == "y":
            lihat_kamar()
    elif pilihan == "3":
        hasil = [k for k in daftar_kamar if k["status_ketersediaan"].lower() == "Terisi"]
        tampilkan_tabel(hasil)
        print("\nApakah ingin kembali ke menu? (y/n)")
        if input().strip().lower() == "y":
            lihat_kamar()
    elif pilihan == "4":
        cari_kamar()
    elif pilihan == "0":
        return
    else:
        print("[GAGAL] Pilihan tidak valid. Silakan pilih opsi 0-4.")

if __name__ == "__main__":
    lihat_kamar()