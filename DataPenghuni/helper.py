
import csv
from pathlib import Path
from datetime import datetime

FOLDER = Path(__file__).resolve().parent

FILE_PENGHUNI = FOLDER / "data_penghuni.csv"
FILE_KAMAR = FOLDER.parent / "DataKamar" / "kamar.csv"
FILE_PROPERTI = FOLDER.parent / "DataProperti" / "properti.csv"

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


# ==============================
# BACA DAN SIMPAN PENGHUNI
# ==============================

def baca_penghuni():
    if not FILE_PENGHUNI.exists():
        FILE_PENGHUNI.parent.mkdir(parents=True, exist_ok=True)

        with open(FILE_PENGHUNI, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM_PENGHUNI)
            writer.writeheader()

        return []

    with open(FILE_PENGHUNI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_penghuni(data):
    with open(FILE_PENGHUNI, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_PENGHUNI,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


# ==============================
# BACA DAN SIMPAN KAMAR
# ==============================

def baca_kamar():
    if not FILE_KAMAR.exists():
        return []

    with open(FILE_KAMAR, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def simpan_kamar(data):
    with open(FILE_KAMAR, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_KAMAR,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


def ubah_status_kamar(no_kamar, id_properti, status):
    data = baca_kamar()

    for kamar in data:
        if (
            kamar.get("nomor_kamar", "").strip().lower() == no_kamar.strip().lower()
            and kamar.get("id_properti", "").strip().lower() == id_properti.strip().lower()
        ):
            kamar["status_ketersediaan"] = status
            simpan_kamar(data)
            return True

    return False


def kamar_tersedia(no_kamar, id_properti):
    for kamar in baca_kamar():
        if (
            kamar.get("nomor_kamar", "").strip().lower() == no_kamar.strip().lower()
            and kamar.get("id_properti", "").strip().lower() == id_properti.strip().lower()
            and kamar.get("status_ketersediaan", "").strip().lower() == "tersedia"
        ):
            return True

    return False


# ==============================
# DATA PROPERTI
# ==============================

def baca_properti():
    if not FILE_PROPERTI.exists():
        return []

    with open(FILE_PROPERTI, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# ==============================
# GENERATE ID
# ==============================

def generate_id():
    nomor_terbesar = 0

    for penghuni in baca_penghuni():
        id_penghuni = penghuni.get("id_penghuni", "").strip()

        if id_penghuni.startswith("PG"):
            try:
                nomor = int(id_penghuni[2:])
                nomor_terbesar = max(nomor_terbesar, nomor)
            except ValueError:
                continue

    return f"PG{nomor_terbesar + 1:03d}"


# ==============================
# VALIDASI TANGGAL
# ==============================

def tanggal_valid(tanggal):
    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


# ==============================
# TAMPILKAN TABEL
# ==============================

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

    for p in data:
        print(
            f"{p.get('id_penghuni', ''):<9}"
            f"{p.get('nama', '')[:18]:<20}"
            f"{p.get('no_hp', ''):<16}"
            f"{p.get('ktp', ''):<20}"
            f"{p.get('jenis_kelamin', '')[:10]:<12}"
            f"{p.get('id_properti', ''):<13}"
            f"{p.get('no_kamar', ''):<10}"
            f"{p.get('tanggal_masuk', ''):<13}"
            f"{p.get('tanggal_keluar') or '-':<13}"
            f"{p.get('status', ''):<12}"
        )

    print("=" * 145)
    print(f"Total data: {len(data)}")
