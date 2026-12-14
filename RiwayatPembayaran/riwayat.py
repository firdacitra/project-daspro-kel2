
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("penghuni")
# ======================================

from RiwayatPembayaran.helper import cari_riwayat, format_rupiah


def tampilkan_riwayat(id_penghuni):
    cek_akses("penghuni")
    while True:
        data = cari_riwayat(id_penghuni)

        print("\n" + "=" * 110)
        print("                         RIWAYAT PEMBAYARAN")
        print("=" * 110)

        if not data:
            print("Belum ada riwayat pembayaran.")
            print("=" * 110)
            input("\nTekan Enter untuk kembali...")
            return

        print(
            f"{'No':<5}"
            f"{'ID Pembayaran':<18}"
            f"{'Periode':<18}"
            f"{'Tanggal Bayar':<18}"
            f"{'Jumlah':<18}"
            f"{'Metode':<15}"
            f"{'Status':<20}"
        )

        print("-" * 110)

        for nomor, pembayaran in enumerate(data, start=1):
            id_pembayaran = pembayaran.get("id_pembayaran") or "-"
            periode = pembayaran.get("bulan") or "-"
            tanggal = pembayaran.get("tanggal_bayar") or "-"
            jumlah = format_rupiah(pembayaran.get("jumlah_bayar"))
            metode = pembayaran.get("metode_pembayaran") or "-"
            status = pembayaran.get("status") or "-"

            print(
                f"{nomor:<5}"
                f"{id_pembayaran:<18}"
                f"{periode:<18}"
                f"{tanggal:<18}"
                f"{jumlah:<18}"
                f"{metode:<15}"
                f"{status:<20}"
            )

        print("=" * 110)

        print("\nMENU RIWAYAT")
        print("1. Cari Riwayat Pembayaran")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            cari_berdasarkan_id(id_penghuni)

        elif pilihan == "0":
            return

        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk mencoba lagi...")


def cari_berdasarkan_id(id_penghuni):
    data = cari_riwayat(id_penghuni)

    if not data:
        print("\nBelum ada riwayat pembayaran.")
        input("\nTekan Enter untuk kembali...")
        return

    id_cari = input("\nMasukkan ID pembayaran (0 untuk kembali): ").strip()

    if id_cari == "0":
        return

    ditemukan = None

    for pembayaran in data:
        id_data = (pembayaran.get("id_pembayaran") or "").strip()

        if id_data.lower() == id_cari.lower():
            ditemukan = pembayaran
            break

    if ditemukan is None:
        print("\nRiwayat pembayaran tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return

    print("\n" + "=" * 55)
    print("             DETAIL RIWAYAT PEMBAYARAN")
    print("=" * 55)

    print(f"ID Pembayaran   : {ditemukan.get('id_pembayaran') or '-'}")
    print(f"ID Penghuni     : {ditemukan.get('id_penghuni') or '-'}")
    print(f"Nama Penghuni   : {ditemukan.get('nama_penghuni') or '-'}")
    print(f"Nomor Kamar     : {ditemukan.get('no_kamar') or '-'}")
    print(f"Periode         : {ditemukan.get('bulan') or '-'}")
    print(f"Tanggal Bayar   : {ditemukan.get('tanggal_bayar') or '-'}")
    print(f"Jumlah Bayar    : {format_rupiah(ditemukan.get('jumlah_bayar'))}")
    print(f"Metode          : {ditemukan.get('metode_pembayaran') or '-'}")
    print(f"Status          : {ditemukan.get('status') or '-'}")

    print("=" * 55)

    input("\nTekan Enter untuk kembali...")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        tampilkan_riwayat(sys.argv[1])
    else:
        print("ID penghuni tidak diberikan.")
        print("Riwayat harus dibuka melalui dashboard penghuni.")
