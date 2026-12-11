
import csv
from pathlib import Path

from kamar_data import baca_kamar, simpan_kamar
from read import format_rupiah


# Lokasi file properti
FOLDER = Path(__file__).resolve().parent
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"


# Template tipe kamar beserta harga standar
TEMPLATE_KAMAR = [
    ("Standar", 700000),
    ("Premium", 850000),
    ("VIP", 1000000),
    ("VVIP", 2000000),
]


def baca_properti():
    if not FILE_PROPERTI.exists():
        return []

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def tampilkan_properti():
    data = baca_properti()

    print("\n" + "=" * 85)
    print("                         DAFTAR PROPERTI")
    print("=" * 85)

    if not data:
        print("Belum ada data properti.")
        print("=" * 85)
        return False

    print(
        f"{'ID PROPERTI':<18}"
        f"{'NAMA KOS':<25}"
        f"{'ALAMAT':<42}"
    )
    print("-" * 85)

    for properti in data:
        print(
            f"{properti['id_properti']:<18}"
            f"{properti['nama_kos'][:23]:<25}"
            f"{properti['alamat'][:40]:<42}"
        )

    print("=" * 85)
    return True


def pilih_properti():
    data_properti = baca_properti()

    if not data_properti:
        print("\nBelum ada data properti!")
        print("Silakan tambahkan properti terlebih dahulu.")
        return None

    tampilkan_properti()

    while True:
        id_properti = input(
            "\nMasukkan ID properti (0 untuk batal): "
        ).strip().upper()

        if id_properti == "0":
            return None

        properti = next(
            (
                p for p in data_properti
                if p["id_properti"].strip().upper() == id_properti
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan!")


def tampilkan_kamar_properti(daftar_kamar, id_properti):
    kamar_properti = [
        kamar for kamar in daftar_kamar
        if kamar["id_properti"].strip().upper() == id_properti.upper()
    ]

    print("\n" + "=" * 95)
    print(f"                 DAFTAR KAMAR PROPERTI {id_properti}")
    print("=" * 95)

    if not kamar_properti:
        print("Belum ada kamar di properti ini.")
    else:
        print(
            f"{'ID KAMAR':<12}"
            f"{'NO KAMAR':<15}"
            f"{'TIPE KAMAR':<18}"
            f"{'HARGA SEWA':<22}"
            f"{'STATUS':<15}"
        )
        print("-" * 95)

        for kamar in kamar_properti:
            print(
                f"{kamar['id_kamar']:<12}"
                f"{kamar['nomor_kamar']:<15}"
                f"{kamar['tipe_kamar']:<18}"
                f"{format_rupiah(kamar['harga_sewa']):<22}"
                f"{kamar['status_ketersediaan']:<15}"
            )

    print("=" * 95)


def buat_id_baru(daftar_kamar):
    if not daftar_kamar:
        return 1

    id_terbesar = max(
        int(kamar["id_kamar"]) for kamar in daftar_kamar
    )

    return id_terbesar + 1


def nomor_sudah_ada(daftar_kamar, nomor, id_properti):
    for kamar in daftar_kamar:
        if (
            kamar["nomor_kamar"].strip().lower() == nomor.strip().lower()
            and kamar["id_properti"].strip().upper() == id_properti.upper()
        ):
            return True

    return False


def pilih_tipe():
    print("\nPilih tipe kamar:")

    for i, (nama, harga) in enumerate(TEMPLATE_KAMAR, start=1):
        print(f"{i}. {nama} - {format_rupiah(harga)}")

    nomor_lainnya = len(TEMPLATE_KAMAR) + 1
    print(f"{nomor_lainnya}. Lainnya (masukkan tipe dan harga sendiri)")

    while True:
        pilihan = input(
            f"Pilih (1-{nomor_lainnya}): "
        ).strip()

        if pilihan.isdigit() and 1 <= int(pilihan) <= len(TEMPLATE_KAMAR):
            return TEMPLATE_KAMAR[int(pilihan) - 1][0]

        if pilihan == str(nomor_lainnya):
            while True:
                tipe = input("Masukkan tipe kamar: ").strip()

                if tipe:
                    return tipe

                print("[GAGAL] Tipe kamar tidak boleh kosong.")

        print("[GAGAL] Pilihan tidak valid. Silakan pilih lagi.")


def cari_harga_tipe(daftar_kamar, tipe):
    for nama, harga in TEMPLATE_KAMAR:
        if nama.lower() == tipe.lower():
            return nama, harga

    for kamar in reversed(daftar_kamar):
        if kamar["tipe_kamar"].lower() == tipe.lower():
            return kamar["tipe_kamar"], int(kamar["harga_sewa"])

    return tipe, None


def tambah_kamar():
    while True:
        print("\n==================== TAMBAH KAMAR ====================")

        daftar_kamar = baca_kamar()

        # Memilih properti terlebih dahulu
        properti = pilih_properti()

        if properti is None:
            print("\nTambah kamar dibatalkan.")
            return

        id_properti = properti["id_properti"]

        print(f"\nProperti Dipilih: {properti['nama_kos']}")
        print(f"ID Properti     : {id_properti}")
        print(f"Alamat          : {properti['alamat']}")

        tampilkan_kamar_properti(daftar_kamar, id_properti)

        # Input nomor kamar
        while True:
            nomor = input(
                "\nNomor kamar (ketik 'batal' untuk keluar): "
            ).strip()

            if nomor.lower() == "batal":
                print("Tambah kamar dibatalkan.")
                return

            if not nomor:
                print("[GAGAL] Nomor kamar tidak boleh kosong.")

            elif nomor_sudah_ada(daftar_kamar, nomor, id_properti):
                print(
                    f"[GAGAL] Kamar {nomor} sudah ada "
                    f"di properti {id_properti}."
                )

            else:
                break

        # Memilih tipe kamar
        tipe = pilih_tipe()
        tipe, harga_default = cari_harga_tipe(daftar_kamar, tipe)

        # Input harga sewa
        while True:
            if harga_default is not None:
                harga = input(
                    f"Harga sewa per bulan "
                    f"[{format_rupiah(harga_default)}] "
                    "(Enter = pakai harga ini): "
                ).strip()

                if harga == "":
                    harga = harga_default
                    break

            else:
                harga = input("Harga sewa per bulan (Rp): ").strip()

            if str(harga).isdigit() and int(harga) > 0:
                harga = int(harga)
                break

            print("[GAGAL] Harga harus berupa angka lebih dari 0.")

        # Menyimpan kamar baru
        kamar_baru = {
            "id_kamar": buat_id_baru(daftar_kamar),
            "id_properti": id_properti,
            "nomor_kamar": nomor,
            "tipe_kamar": tipe,
            "harga_sewa": int(harga),
            "status_ketersediaan": "Tersedia",
        }

        daftar_kamar.append(kamar_baru)
        simpan_kamar(daftar_kamar)

        print("\n[SUKSES] Kamar berhasil ditambahkan!")
        print(f"ID Kamar     : {kamar_baru['id_kamar']}")
        print(f"ID Properti  : {id_properti}")
        print(f"Nama Kos     : {properti['nama_kos']}")
        print(f"Nomor Kamar  : {nomor}")
        print(f"Tipe Kamar   : {tipe}")
        print(f"Harga Sewa   : {format_rupiah(harga)}")

        tampilkan_kamar_properti(daftar_kamar, id_properti)

        lagi = input(
            "\nTambah kamar lagi di properti ini? (y/n): "
        ).strip().lower()

        if lagi != "y":
            print("\nSelesai menambahkan kamar.")
            return


if __name__ == "__main__":
    tambah_kamar()
