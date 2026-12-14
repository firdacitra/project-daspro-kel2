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
from datetime import datetime, timedelta

from helper import (
    baca_penghuni,
    simpan_penghuni,
    baca_properti,
    baca_kamar,
    generate_id,
    kamar_tersedia,
    ubah_status_kamar,
    tanggal_valid,
    tampilkan_tabel_penghuni
)


def hitung_kamar_tersedia(id_properti):
    return len([
        kamar for kamar in baca_kamar()
        if kamar.get("id_properti", "").strip().lower()
        == id_properti.strip().lower()
        and kamar.get("status_ketersediaan", "").strip().lower()
        == "tersedia"
    ])


def pilih_properti():
    data_properti = baca_properti()

    if not data_properti:
        print("\n[GAGAL] Belum ada data properti.")
        return None

    print("\n========== DAFTAR PROPERTI ==========")
    for properti in data_properti:
        jumlah = hitung_kamar_tersedia(properti.get("id_properti", ""))

        if jumlah == 0:
            info = "(Penuh)"
        else:
            info = f"(Tersedia: {jumlah} kamar)"

        print(
            f"{properti.get('id_properti', '')} - "
            f"{properti.get('nama_kos', '')} {info}"
        )

    while True:
        pilihan = input(
            "\nMasukkan ID properti (0 untuk kembali): "
        ).strip()

        if pilihan == "0":
            return None

        properti = next(
            (
                p for p in data_properti
                if p.get("id_properti", "").strip().lower()
                == pilihan.lower()
            ),
            None
        )

        if not properti:
            print("[GAGAL] ID properti tidak ditemukan. Silakan coba lagi.")
            continue

        if hitung_kamar_tersedia(properti["id_properti"]) == 0:
            print("[GAGAL] Tidak ada kamar tersedia di properti ini.")
            continue

        return properti


def tampilkan_kamar(id_properti):
    data_kamar = [
        kamar for kamar in baca_kamar()
        if kamar.get("id_properti", "").strip().lower()
        == id_properti.strip().lower()
    ]

    print("\n========== DAFTAR KAMAR ==========")

    if not data_kamar:
        print("Belum ada kamar di properti ini.")
        return False

    print(
        f"{'NO KAMAR':<15}"
        f"{'TIPE':<18}"
        f"{'HARGA SEWA':<18}"
        f"{'STATUS':<15}"
    )
    print("-" * 66)

    for kamar in data_kamar:
        print(
            f"{kamar.get('nomor_kamar', ''):<15}"
            f"{kamar.get('tipe_kamar', ''):<18}"
            f"{kamar.get('harga_sewa', ''):<18}"
            f"{kamar.get('status_ketersediaan', ''):<15}"
        )

    return True


def input_nama():
    while True:
        nama = input("\nNama lengkap: ").strip()

        if not nama:
            print("[GAGAL] Nama wajib diisi.")
            continue

        if not nama.replace(" ", "").isalpha():
            print("[GAGAL] Nama tidak boleh mengandung angka atau simbol.")
            continue

        return nama.strip().title()


def input_no_hp():
    while True:
        no_hp = input("Nomor HP: ").strip()

        if not no_hp.isdigit():
            print("[GAGAL] Nomor HP harus berupa angka.")
            continue

        if not 11 <= len(no_hp) <= 13:
            print("[GAGAL] Nomor HP harus terdiri dari 11–13 digit.")
            continue

        return no_hp


def input_ktp(data_penghuni):
    # Mengembalikan (ktp, penghuni_nonaktif). penghuni_nonaktif berisi
    # baris lama jika KTP milik penghuni nonaktif yang diaktifkan kembali.
    while True:
        ktp = input("Nomor KTP: ").strip()

        if not ktp.isdigit() or len(ktp) != 16:
            print("[GAGAL] Nomor KTP harus terdiri dari tepat 16 digit.")
            continue

        ditemukan = next(
            (
                p for p in data_penghuni
                if p.get("ktp", "").strip() == ktp
            ),
            None
        )

        if ditemukan is None:
            return ktp, None

        if ditemukan.get("status", "").strip().lower() == "aktif":
            print("[GAGAL] Nomor KTP sudah terdaftar sebagai penghuni aktif.")
            continue

        while True:
            jawab = input(
                f"Data KTP ditemukan atas nama {ditemukan.get('nama', '')} "
                "(Status: Nonaktif). Aktifkan kembali penghuni ini? (y/n): "
            ).strip().lower()

            if jawab in ["y", "n"]:
                break

            print("[GAGAL] Masukkan y atau n.")

        if jawab == "y":
            return ktp, ditemukan


def input_jenis_kelamin():
    while True:
        jenis_kelamin = input(
            "Jenis kelamin (L/P): "
        ).strip().upper()

        if jenis_kelamin == "L":
            return "Laki-laki"

        if jenis_kelamin == "P":
            return "Perempuan"

        print("[GAGAL] Masukkan L untuk Laki-laki atau P untuk Perempuan.")


def input_alamat():
    while True:
        alamat = input("Alamat asal: ").strip()

        if alamat:
            return alamat

        print("[GAGAL] Alamat asal wajib diisi.")


def pilih_kamar(id_properti):
    while True:
        kamar_tersedia_list = [
            kamar for kamar in baca_kamar()
            if kamar.get("id_properti", "").strip().lower()
            == id_properti.strip().lower()
            and kamar.get("status_ketersediaan", "").strip().lower()
            == "tersedia"
        ]

        if not kamar_tersedia_list:
            print("\n[GAGAL] Tidak ada kamar yang tersedia.")
            return None

        print("\n========== KAMAR TERSEDIA ==========")
        print(f"{'NO KAMAR':<15}{'TIPE':<18}{'HARGA SEWA':<18}")
        print("-" * 51)

        for kamar in kamar_tersedia_list:
            print(
                f"{kamar.get('nomor_kamar', ''):<15}"
                f"{kamar.get('tipe_kamar', ''):<18}"
                f"{kamar.get('harga_sewa', ''):<18}"
            )

        while True:
            no_kamar = input(
                "\nNomor kamar (0 untuk batal): "
            ).strip()

            if no_kamar == "0":
                return None

            if kamar_tersedia(no_kamar, id_properti):
                return no_kamar

            print(
                "[GAGAL] Kamar tidak ditemukan atau sudah terisi."
            )


def input_tanggal_masuk():
    hari_ini = datetime.today().date()

    while True:
        tanggal = input(
            "Tanggal masuk (YYYY-MM-DD): "
        ).strip()

        if not tanggal_valid(tanggal):
            print("[GAGAL] Format tanggal harus YYYY-MM-DD.")
            continue

        tanggal_date = datetime.strptime(
            tanggal, "%Y-%m-%d"
        ).date()

        if tanggal_date < hari_ini:
            print("[GAGAL] Tanggal masuk tidak boleh sebelum hari ini.")
            continue

        batas_maksimal = (datetime.now() + timedelta(days=60)).date()

        if tanggal_date > batas_maksimal:
            print("[GAGAL] Tanggal masuk maksimal 2 bulan dari hari ini.")
            continue

        return tanggal


def konfirmasi_tambah_lagi():
    while True:
        pilihan = input(
            "\nTambah penghuni lagi? (y/n): "
        ).strip().lower()

        if pilihan in ["y", "n"]:
            return pilihan

        print("[GAGAL] Masukkan y atau n.")


def tampilkan_hasil_simpan(data):
    print("\n" + "=" * 145)
    print("                         DATA PENGHUNI BERHASIL DISIMPAN")
    print("=" * 145)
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
            f"{penghuni.get('id_penghuni', ''):<9}"
            f"{penghuni.get('nama', '')[:18]:<20}"
            f"{penghuni.get('no_hp', ''):<16}"
            f"{penghuni.get('ktp', ''):<20}"
            f"{penghuni.get('jenis_kelamin', '')[:10]:<12}"
            f"{penghuni.get('id_properti', ''):<13}"
            f"{penghuni.get('no_kamar', ''):<10}"
            f"{penghuni.get('tanggal_masuk', ''):<13}"
            f"{penghuni.get('tanggal_keluar') or '-':<13}"
            f"{penghuni.get('status', ''):<12}"
        )

    print("=" * 145)


def tambah_penghuni():
    while True:
        print("\n========== TAMBAH DATA PENGHUNI ==========")

        properti = pilih_properti()

        if properti is None:
            return

        id_properti = properti["id_properti"]

        # Tabel kamar tersedia (satu kali) + pilih kamar di awal
        no_kamar = pilih_kamar(id_properti)

        if no_kamar is None:
            print("\nProses penambahan penghuni dibatalkan.")
            return

        data_penghuni = baca_penghuni()

        # Cek KTP dulu (untuk kemungkinan aktivasi ulang penghuni nonaktif)
        print("\n--- Data Penghuni ---")
        ktp, penghuni_lama = input_ktp(data_penghuni)

        if penghuni_lama is None:
            nama = input_nama()
            no_hp = input_no_hp()
            jenis_kelamin = input_jenis_kelamin()
            alamat_asal = input_alamat()

        tanggal_masuk = input_tanggal_masuk()

        # Periksa ulang ketersediaan kamar sebelum menyimpan
        if not kamar_tersedia(no_kamar, id_properti):
            print(
                "\n[GAGAL] Kamar sudah tidak tersedia. "
                "Silakan ulangi proses."
            )
            continue

        if penghuni_lama is None:
            penghuni_simpan = {
                "id_penghuni": generate_id(),
                "nama": nama,
                "no_hp": no_hp,
                "ktp": ktp,
                "jenis_kelamin": jenis_kelamin,
                "alamat_asal": alamat_asal,
                "id_properti": id_properti,
                "no_kamar": no_kamar,
                "tanggal_masuk": tanggal_masuk,
                "tanggal_keluar": "-",
                "status": "Aktif"
            }
            data_penghuni.append(penghuni_simpan)
            data_lama = None
        else:
            # Update baris lama (tanpa membuat ID/baris baru)
            penghuni_simpan = penghuni_lama
            data_lama = dict(penghuni_lama)
            penghuni_simpan["id_properti"] = id_properti
            penghuni_simpan["no_kamar"] = no_kamar
            penghuni_simpan["status"] = "Aktif"
            penghuni_simpan["tanggal_masuk"] = tanggal_masuk
            penghuni_simpan["tanggal_keluar"] = "-"

        # Simpan data penghuni dan ubah status kamar
        try:
            simpan_penghuni(data_penghuni)

            if not ubah_status_kamar(
                no_kamar, id_properti, "Terisi"
            ):
                if data_lama is None:
                    data_penghuni.pop()
                else:
                    penghuni_simpan.update(data_lama)

                simpan_penghuni(data_penghuni)

                print(
                    "\n[GAGAL] Status kamar tidak berhasil diperbarui. "
                    "Data penghuni dibatalkan."
                )
                continue

        except (OSError, csv.Error) as error:
            print(f"\n[GAGAL] Data tidak berhasil disimpan: {error}")
            return

        print("\n[SUKSES] Data penghuni berhasil ditambahkan.")
        tampilkan_hasil_simpan([penghuni_simpan])

        if konfirmasi_tambah_lagi() == "n":
            return


if __name__ == "__main__":
    tambah_penghuni()
