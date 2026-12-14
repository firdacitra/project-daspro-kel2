
import csv
from pathlib import Path
from datetime import datetime

# ==========================================
# LOKASI FILE
# ==========================================

FOLDER = Path(__file__).resolve().parent

FILE_PENGHUNI = FOLDER / "data_penghuni.csv"
FILE_KAMAR = FOLDER.parent / "DataKamar" / "kamar.csv"
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"


# ==========================================
# STRUKTUR KOLOM CSV
# ==========================================

KOLOM_PENGHUNI = [
    "id_penghuni",
    "nama",
    "no_hp",
    "ktp",
    "jenis_kelamin",
    "alamat_asal",
    "id_properti",
    "no_kamar",
    "tanggal_masuk",
    "tanggal_keluar",
    "status"
]

KOLOM_KAMAR = [
    "id_kamar",
    "id_properti",
    "nomor_kamar",
    "tipe_kamar",
    "harga_sewa",
    "status_ketersediaan"
]


# ==========================================
# MEMBACA DAN MENYIMPAN PENGHUNI
# ==========================================

def baca_penghuni():
    if not FILE_PENGHUNI.exists() or FILE_PENGHUNI.stat().st_size == 0:
        simpan_penghuni([])
        return []

    with open(
        FILE_PENGHUNI,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != KOLOM_PENGHUNI:
            raise ValueError(
                "Struktur kolom data_penghuni.csv tidak sesuai. "
                "Periksa header CSV terlebih dahulu."
            )

        return [
            {kolom: (row.get(kolom) or "") for kolom in KOLOM_PENGHUNI}
            for row in reader
        ]


def simpan_penghuni(data):
    with open(
        FILE_PENGHUNI,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_PENGHUNI,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(data)


# ==========================================
# MEMBACA DAN MENYIMPAN KAMAR
# ==========================================

def baca_kamar():
    if not FILE_KAMAR.exists() or FILE_KAMAR.stat().st_size == 0:
        return []

    with open(
        FILE_KAMAR,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != KOLOM_KAMAR:
            raise ValueError(
                "Struktur kolom kamar.csv tidak sesuai. "
                "Periksa header CSV terlebih dahulu."
            )

        return [
            {kolom: (row.get(kolom) or "") for kolom in KOLOM_KAMAR}
            for row in reader
        ]


def simpan_kamar(data):
    with open(
        FILE_KAMAR,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_KAMAR,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(data)


# ==========================================
# MENGUBAH STATUS KAMAR
# ==========================================

def ubah_status_kamar(no_kamar, id_properti, status):
    data_kamar = baca_kamar()

    for kamar in data_kamar:
        nomor = (kamar.get("nomor_kamar") or "").strip()
        properti = (kamar.get("id_properti") or "").strip()

        if (
            nomor.lower() == (no_kamar or "").strip().lower()
            and properti.lower() == (id_properti or "").strip().lower()
        ):
            kamar["status_ketersediaan"] = status
            simpan_kamar(data_kamar)
            return True

    return False


# ==========================================
# MEMERIKSA KETERSEDIAAN KAMAR
# ==========================================

def kamar_tersedia(no_kamar, id_properti):
    data_kamar = baca_kamar()

    for kamar in data_kamar:
        nomor = (kamar.get("nomor_kamar") or "").strip()
        properti = (kamar.get("id_properti") or "").strip()
        status = (kamar.get("status_ketersediaan") or "").strip().lower()

        if (
            nomor.lower() == (no_kamar or "").strip().lower()
            and properti.lower() == (id_properti or "").strip().lower()
            and status == "tersedia"
        ):
            return True

    return False


# ==========================================
# MEMBACA DATA PROPERTI
# ==========================================

def baca_properti():
    if not FILE_PROPERTI.exists() or FILE_PROPERTI.stat().st_size == 0:
        return []

    with open(
        FILE_PROPERTI,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)
        return [
            {k: (v or "") for k, v in row.items() if k is not None}
            for row in reader
        ]


# ==========================================
# MEMBUAT ID PENGHUNI OTOMATIS
# ==========================================

def generate_id():
    data = baca_penghuni()
    nomor_terbesar = 0

    for penghuni in data:
        id_penghuni = (penghuni.get("id_penghuni") or "").strip().upper()

        if id_penghuni.startswith("PG"):
            try:
                nomor = int(id_penghuni[2:])
                nomor_terbesar = max(nomor_terbesar, nomor)
            except ValueError:
                continue

    return f"PG{nomor_terbesar + 1:03d}"


# ==========================================
# VALIDASI TANGGAL
# ==========================================

def tanggal_valid(tanggal):
    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


# ==========================================
# MENAMPILKAN TABEL PENGHUNI
# ==========================================

def tampilkan_tabel_penghuni(data):
    print("\n" + "=" * 145)
    print("                         DATA PENGHUNI TEMAN KOS")
    print("=" * 145)

    if not data:
        print("Data penghuni tidak ditemukan.")
        print("=" * 145)
        return

    print(
        f"{'ID':<9}"
        f"{'NAMA':<20}"
        f"{'NO HP':<16}"
        f"{'NO KTP':<20}"
        f"{'JK':<12}"
        f"{'PROPERTI':<13}"
        f"{'KAMAR':<10}"
        f"{'TGL MASUK':<13}"
        f"{'TGL KELUAR':<13}"
        f"{'STATUS':<12}"
    )

    print("-" * 145)

    for penghuni in data:
        print(
            f"{(penghuni.get('id_penghuni') or '-'):<9}"
            f"{(penghuni.get('nama') or '-')[:18]:<20}"
            f"{(penghuni.get('no_hp') or '-'):<16}"
            f"{(penghuni.get('ktp') or '-'):<20}"
            f"{(penghuni.get('jenis_kelamin') or '-')[:10]:<12}"
            f"{(penghuni.get('id_properti') or '-'):<13}"
            f"{(penghuni.get('no_kamar') or '-'):<10}"
            f"{(penghuni.get('tanggal_masuk') or '-'):<13}"
            f"{(penghuni.get('tanggal_keluar') or '-'):<13}"
            f"{(penghuni.get('status') or '-'):<12}"
        )

    print("=" * 145)
    print(f"Total data: {len(data)}")
