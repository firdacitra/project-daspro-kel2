
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE_LAPORAN = (
    PROJECT_DIR / "DataFasilitas" / "laporan_fasilitas.csv"
)

FILE_FASILITAS = (
    PROJECT_DIR / "DataFasilitas" / "fasilitas.csv"
)


def baca_csv(file_path):
    if not file_path.exists() or file_path.stat().st_size == 0:
        return []

    try:
        with open(
            file_path,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            return list(csv.DictReader(file))

    except (OSError, csv.Error, UnicodeError) as error:
        print(f"[GAGAL] Tidak dapat membaca file: {error}")
        return []


def cari_laporan_penghuni(id_penghuni):
    semua_laporan = baca_csv(FILE_LAPORAN)
    hasil = []

    for laporan in semua_laporan:
        id_data = (laporan.get("id_penghuni") or "").strip()

        if id_data.lower() == str(id_penghuni).strip().lower():
            hasil.append(laporan)

    hasil.sort(
        key=lambda laporan: laporan.get("tanggal_laporan") or "",
        reverse=True
    )

    return hasil


def cari_fasilitas(id_fasilitas):
    semua_fasilitas = baca_csv(FILE_FASILITAS)

    for fasilitas in semua_fasilitas:
        id_data = (fasilitas.get("id_fasilitas") or "").strip()

        if id_data.upper() == str(id_fasilitas).strip().upper():
            return fasilitas

    return None


def nama_fasilitas(id_fasilitas):
    fasilitas = cari_fasilitas(id_fasilitas)

    if fasilitas:
        return fasilitas.get("nama_fasilitas") or "-"

    return "Fasilitas tidak ditemukan"
