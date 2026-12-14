
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

import csv
from pathlib import Path

from kamar_data import baca_kamar, simpan_kamar
from read import format_rupiah

FOLDER = Path(__file__).resolve().parent
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"

TEMPLATE_KAMAR = [
    ("Standar", 700000),
    ("Premium", 850000),
    ("VIP", 1000000),
    ("VVIP", 2000000),
]


def baca_properti():
    if not FILE_PROPERTI.exists():
        return []

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return [
            {k: (v or "") for k, v in row.items() if k is not None}
            for row in reader
        ]


def tampilkan_properti(data):
    print("\n" + "=" * 85)
    print("                         DAFTAR PROPERTI")
    print("=" * 85)

    if not data:
        print("Belum ada data properti.")
        print("=" * 85)
        return

    print(f"{'ID PROPERTI':<18}{'NAMA KOS':<25}{'ALAMAT':<42}")
    print("-" * 85)

    for properti in data:
        print(
            f"{(properti.get('id_properti') or ''):<18}"
            f"{(properti.get('nama_kos') or '')[:23]:<25}"
            f"{(properti.get('alamat') or '')[:40]:<42}"
        )

    print("=" * 85)


def pilih_properti():
    data = baca_properti()

    if not data:
        print("\nBelum ada data properti. Tambahkan properti terlebih dahulu.")
        return None

    while True:
        tampilkan_properti(data)

        id_properti = input(
            "\nMasukkan ID properti (0 untuk batal): "
        ).strip().upper()

        if id_properti == "0":
            return None

        properti = next(
            (
                p for p in data
                if (p.get("id_properti") or "").strip().upper() == id_properti
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] ID properti tidak ditemukan. Silakan masukkan ulang.")


def tampilkan_kamar_properti(daftar_kamar, id_properti):
    kamar_properti = [
        kamar for kamar in daftar_kamar
        if (kamar.get("id_properti") or "").strip().upper()
        == (id_properti or "").strip().upper()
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
                f"{(kamar.get('id_kamar') or ''):<12}"
                f"{(kamar.get('nomor_kamar') or ''):<15}"
                f"{(kamar.get('tipe_kamar') or ''):<18}"
                f"{format_rupiah(kamar.get('harga_sewa') or 0):<22}"
                f"{(kamar.get('status_ketersediaan') or ''):<15}"
            )

    print("=" * 95)


def buat_id_baru(daftar_kamar):
    nomor_terbesar = 0

    for kamar in daftar_kamar:
        try:
            nomor = int((kamar.get("id_kamar") or "0").strip())
            nomor_terbesar = max(nomor_terbesar, nomor)
        except (ValueError, TypeError):
            continue

    return str(nomor_terbesar + 1)


def nomor_sudah_ada(daftar_kamar, nomor, id_properti):
    return any(
        (kamar.get("nomor_kamar") or "").strip().lower()
        == (nomor or "").strip().lower()
        and (kamar.get("id_properti") or "").strip().upper()
        == (id_properti or "").strip().upper()
        for kamar in daftar_kamar
    )


def pilih_tipe():
    print("\nPilih tipe kamar:")

    for i, (nama, harga) in enumerate(TEMPLATE_KAMAR, start=1):
        print(f"{i}. {nama} - {format_rupiah(harga)}")

    nomor_lainnya = len(TEMPLATE_KAMAR) + 1
    print(f"{nomor_lainnya}. Lainnya (masukkan tipe dan harga sendiri)")

    while True:
        pilihan = input(f"Pilih (1-{nomor_lainnya}): ").strip()

        if pilihan.isdigit():
            angka = int(pilihan)

            if 1 <= angka <= len(TEMPLATE_KAMAR):
                return TEMPLATE_KAMAR[angka - 1]

            if angka == nomor_lainnya:
                while True:
                    tipe = input("Masukkan tipe kamar: ").strip()

                    if tipe:
                        return tipe, None

                    print("[GAGAL] Tipe kamar tidak boleh kosong.")

        print("[GAGAL] Pilihan tidak valid. Silakan pilih lagi.")


def input_harga(harga_default):
    while True:
        if harga_default is not None:
            harga_input = input(
                f"Harga sewa per bulan [{format_rupiah(harga_default)}] "
                "(Enter untuk harga default): "
            ).strip()

            if not harga_input:
                return int(harga_default)
        else:
            harga_input = input("Harga sewa per bulan (Rp): ").strip()

        if harga_input.isdigit() and int(harga_input) > 0:
            return int(harga_input)

        print("[GAGAL] Harga harus berupa angka lebih dari 0.")


def tambah_kamar():
    while True:
        print("\n==================== TAMBAH KAMAR ====================")

        daftar_kamar = baca_kamar()
        properti = pilih_properti()

        if properti is None:
            print("\nTambah kamar dibatalkan.")
            return

        id_properti = properti["id_properti"]

        print(f"\nProperti Dipilih: {properti['nama_kos']}")
        print(f"ID Properti     : {id_properti}")
        print(f"Alamat          : {properti['alamat']}")

        tampilkan_kamar_properti(daftar_kamar, id_properti)

        while True:
            nomor = input(
                "\nNomor kamar (ketik 'batal' untuk keluar): "
            ).strip()

            if nomor.lower() == "batal":
                print("Tambah kamar dibatalkan.")
                return

            if not nomor:
                print("[GAGAL] Nomor kamar tidak boleh kosong.")
                continue

            if nomor_sudah_ada(daftar_kamar, nomor, id_properti):
                print(f"[GAGAL] Nomor kamar {nomor} sudah digunakan.")
                continue

            break

        tipe, harga_default = pilih_tipe()
        harga = input_harga(harga_default)

        kamar_baru = {
            "id_kamar": buat_id_baru(daftar_kamar),
            "id_properti": id_properti,
            "nomor_kamar": nomor,
            "tipe_kamar": tipe,
            "harga_sewa": str(harga),
            "status_ketersediaan": "Tersedia"
        }

        daftar_kamar.append(kamar_baru)

        try:
            simpan_kamar(daftar_kamar)
            print("\n[SUKSES] Kamar berhasil ditambahkan!")
            print(f"ID Kamar     : {kamar_baru['id_kamar']}")
            print(f"ID Properti  : {id_properti}")
            print(f"Nama Kos     : {properti['nama_kos']}")
            print(f"Nomor Kamar  : {nomor}")
            print(f"Tipe Kamar   : {tipe}")
            print(f"Harga Sewa   : {format_rupiah(harga)}")

        except (OSError, csv.Error) as error:
            print(f"\n[GAGAL] Data kamar tidak berhasil disimpan: {error}")
            return

        tampilkan_kamar_properti(daftar_kamar, id_properti)

        while True:
            lagi = input(
                "\nTambah kamar lagi di properti ini? (y/n): "
            ).strip().lower()

            if lagi in ("y", "n"):
                break

            print("[GAGAL] Masukkan y atau n.")

        if lagi == "n":
            print("\nSelesai menambahkan kamar.")
            return


if __name__ == "__main__":
    tambah_kamar()
