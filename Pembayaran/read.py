
from helper import baca_pembayaran


def tampilkan_tabel_pembayaran(data):
    print("\n" + "=" * 125)
    print("                         DATA PEMBAYARAN TEMAN KOS")
    print("=" * 125)

    if not data:
        print("Belum ada data pembayaran.")
        print("=" * 125)
        return

    print(
        f"{'ID BAYAR':<12}"
        f"{'ID PENGHUNI':<14}"
        f"{'NAMA PENGHUNI':<20}"
        f"{'KAMAR':<9}"
        f"{'JUMLAH':<16}"
        f"{'PERIODE':<20}"
        f"{'TGL BAYAR':<14}"
        f"{'METODE':<12}"
        f"{'STATUS':<15}"
    )

    print("-" * 125)

    for p in data:
        jumlah = int(p["jumlah_bayar"] or 0)
        jumlah_format = f"Rp{jumlah:,}".replace(",", ".")

        print(
            f"{p['id_pembayaran']:<12}"
            f"{p['id_penghuni']:<14}"
            f"{p['nama_penghuni'][:18]:<20}"
            f"{p['no_kamar']:<9}"
            f"{jumlah_format:<16}"
            f"{p['bulan'][:18]:<20}"
            f"{(p['tanggal_bayar'] or '-'):<14}"
            f"{(p['metode_pembayaran'] or '-'):<12}"
            f"{p['status']:<15}"
        )

    print("=" * 125)
    print(f"Total data pembayaran: {len(data)}")


def lihat_pembayaran():
    while True:
        data = baca_pembayaran()

        print("\n========== DATA PEMBAYARAN ==========")
        print("1. Lihat Semua Pembayaran")
        print("2. Filter Berdasarkan Status")
        print("3. Filter Berdasarkan Periode")
        print("0. Kembali")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_tabel_pembayaran(data)

        elif pilihan == "2":
            print("\nStatus Pembayaran:")
            print("1. Belum Lunas")
            print("2. Menunggu Verifikasi")
            print("3. Lunas")

            status = {
                "1": "Belum Lunas",
                "2": "Menunggu Verifikasi",
                "3": "Lunas"
            }

            pilih_status = input("Pilih status: ").strip()

            if pilih_status in status:
                hasil = [
                    p for p in data
                    if p["status"].strip().lower()
                    == status[pilih_status].lower()
                ]

                print(f"\nFilter Status: {status[pilih_status]}")
                tampilkan_tabel_pembayaran(hasil)

            else:
                print("Pilihan status tidak valid!")

        elif pilihan == "3":
            bulan = input(
                "\nMasukkan periode pembayaran: "
            ).strip()

            if bulan:
                hasil = [
                    p for p in data
                    if p["bulan"].strip().lower() == bulan.lower()
                ]

                print(f"\nFilter Periode: {bulan}")
                tampilkan_tabel_pembayaran(hasil)
            else:
                print("Periode tidak boleh kosong!")

        elif pilihan == "0":
            print("Kembali ke menu Pembayaran...")
            break

        else:
            print("Pilihan tidak valid!")

        input("\nTekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    lihat_pembayaran()
