from pembayaran_data import baca_pembayaran


def format_rupiah(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def tampilkan_tabel(daftar_pembayaran):
    if len(daftar_pembayaran) == 0:
        print("\n[INFO] Belum ada data pembayaran.")
        return

    judul = ["ID", "ID Kamar", "Nama Penghuni", "Jumlah Bayar", "Bulan", "Status"]
    baris = []
    for p in daftar_pembayaran:
        baris.append([
            p["id_pembayaran"],
            p["id_kamar"],
            p["nama_penghuni"],
            format_rupiah(p["jumlah_bayar"]),
            p["bulan"],
            p["status"]
        ])

    # lebar tiap kolom ditentukan oleh panjang teks terpanjang di setiap kolom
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


def tampilkan_ringkasan(daftar_pembayaran):
    total = len(daftar_pembayaran)
    total_nominal = sum(int(p["jumlah_bayar"]) for p in daftar_pembayaran)
    print(f"\nTotal pembayaran: {total} | Total nominal: {format_rupiah(total_nominal)}")


def tanya_kembali():
    while True:
        pilihan = input("\nApakah ingin kembali ke menu? (y/n): ").strip().lower()
        if pilihan in ("y", "n"):
            break
        print("[GAGAL] Ketik y atau n saja.")
    if pilihan == "y":
        lihat_pembayaran()


def cari_pembayaran():
    print("\n=================== CARI PEMBAYARAN ===================")
    while True:
        kata = input("Masukkan nama penghuni yang dicari (atau ketik '0' untuk kembali): ").strip().lower()
        if kata == "0":
            lihat_pembayaran()
            return
        if kata == "":
            print("[GAGAL] Nama penghuni tidak boleh kosong.")
            continue
        hasil = [p for p in baca_pembayaran() if kata in p["nama_penghuni"].lower()]
        tampilkan_tabel(hasil)


def filter_per_bulan(daftar_pembayaran):
    while True:
        bulan = input("\nMasukkan bulan (misalnya November): ").strip().lower()
        if bulan != "":
            break
        print("[GAGAL] Bulan tidak boleh kosong.")
    hasil = [p for p in daftar_pembayaran if p["bulan"].lower() == bulan]
    tampilkan_tabel(hasil)
    if len(hasil) > 0:
        tampilkan_ringkasan(hasil)


def lihat_pembayaran():
    print("\n=================== DAFTAR PEMBAYARAN ===================")
    print("1. Semua pembayaran")
    print("2. Pembayaran per bulan")
    print("3. Cari pembayaran berdasarkan nama penghuni")
    print("0. Kembali ke menu utama")
    pilihan = input("Pilih opsi (0-3): ").strip()

    daftar_pembayaran = baca_pembayaran()

    if pilihan == "1":
        tampilkan_tabel(daftar_pembayaran)
        if len(daftar_pembayaran) > 0:
            tampilkan_ringkasan(daftar_pembayaran)
        tanya_kembali()
    elif pilihan == "2":
        filter_per_bulan(daftar_pembayaran)
        tanya_kembali()
    elif pilihan == "3":
        cari_pembayaran()
    elif pilihan == "0":
        return
    else:
        print("[GAGAL] Pilihan tidak valid. Silakan pilih opsi 0-3.")


if __name__ == "__main__":
    lihat_pembayaran()