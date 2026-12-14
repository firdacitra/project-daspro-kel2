# MODUL SESSION SEDERHANA TEMAN KOS
import os
import sys
import subprocess
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

session = {"is_login": False, "role": None, "user_data": None}

KUNCI_ENV = ["TEMANKOS_IS_LOGIN", "TEMANKOS_ROLE", "TEMANKOS_USERNAME", "TEMANKOS_ID_PENGHUNI"]


def muat_session_dari_env():
    # Dipakai agar session ikut terbawa ke menu yang dibuka lewat subprocess
    if os.environ.get("TEMANKOS_IS_LOGIN") == "1":
        session["is_login"] = True
        session["role"] = os.environ.get("TEMANKOS_ROLE")
        session["user_data"] = {
            "username": os.environ.get("TEMANKOS_USERNAME", ""),
            "id_penghuni": os.environ.get("TEMANKOS_ID_PENGHUNI", ""),
        }


def set_session(role, user_data):
    session["is_login"] = True
    session["role"] = role
    session["user_data"] = user_data
    os.environ["TEMANKOS_IS_LOGIN"] = "1"
    os.environ["TEMANKOS_ROLE"] = str(role)
    os.environ["TEMANKOS_USERNAME"] = str(user_data.get("username", "") or "")
    os.environ["TEMANKOS_ID_PENGHUNI"] = str(user_data.get("id_penghuni", "") or "")


def clear_session():
    session["is_login"] = False
    session["role"] = None
    session["user_data"] = None
    for kunci in KUNCI_ENV:
        os.environ.pop(kunci, None)


def arahkan_ke_login():
    file_login = PROJECT_DIR / "Login" / "login.py"
    subprocess.run([sys.executable, str(file_login)], cwd=str(file_login.parent), check=False)


def cek_akses(role_diizinkan):
    if session["is_login"] == True and session["role"] == role_diizinkan:
        return True
    print("\n[AKSES DITOLAK] Anda harus login terlebih dahulu.")
    clear_session()
    arahkan_ke_login()
    sys.exit()


muat_session_dari_env()
