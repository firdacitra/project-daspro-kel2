
import csv
import hashlib
from pathlib import Path

# Lokasi file
FOLDER_LOGIN = Path(__file__).resolve().parent
FILE_USERS = FOLDER_LOGIN / "users.csv"

# Lokasi data penghuni
FILE_PENGHUNI = (
    FOLDER_LOGIN.parent
    / "DataPenghuni"
    / "data_penghuni.csv"
)

KOLOM_USERS = [
    "username",
    "password",
    "role",
    "id_penghuni"
]


def siapkan_file():
    """Membuat users.csv jika belum tersedia."""

    if not FILE_USERS.exists():
        with open(FILE_USERS, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=KOLOM_USERS)
            writer.writeheader()

            # Akun Admin awal
            writer.writerow({
                "username": "admin",
                "password": hash_password("admin123"),
                "role": "admin",
                "id_penghuni": ""
            })


def hash_password(password):
    """Mengubah password menjadi hash SHA-256."""

    return hashlib.sha256(password.encode()).hexdigest()


def baca_users():
    siapkan_file()

    with open(FILE_USERS, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def simpan_users(data):
    with open(FILE_USERS, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=KOLOM_USERS)
        writer.writeheader()
        writer.writerows(data)


def baca_penghuni():
    """Membaca data penghuni dari CSV."""

    if not FILE_PENGHUNI.exists():
        print("File data penghuni tidak ditemukan.")
        return []

    with open(FILE_PENGHUNI, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


def cari_penghuni(id_penghuni):
    """Mencari penghuni berdasarkan ID."""

    data = baca_penghuni()

    for penghuni in data:
        if (penghuni.get("id_penghuni") or "").strip().lower() == id_penghuni.strip().lower():
            return penghuni

    return None


def username_tersedia(username):
    """Memastikan username belum digunakan."""

    data = baca_users()

    for akun in data:
        if akun["username"].lower() == username.lower():
            return False

    return True


def id_sudah_memiliki_akun(id_penghuni):
    """Memastikan ID penghuni belum memiliki akun."""

    data = baca_users()

    for akun in data:
        if akun["id_penghuni"].strip().lower() == id_penghuni.strip().lower():
            return True

    return False
