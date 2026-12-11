
from datetime import datetime

from DataPenghuni.helper import (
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


def pilih_properti():
    data = baca_properti()

    if not data:
        print("\nBelum ada data properti.")
        return None

    print("\n========== DAFTAR PROPERTI ==========")

    for p in data:
        print(f"{p['id_properti']} - {p['nama_kos']}")

    while True:
        pilihan = input("\nMasukkan ID properti (0 untuk kembali): ").strip()

        if pilihan == "0":
            return None

        for p in data:
            if p["id_properti"].lower() == pilihan.lower():
                return p

        print("[GAGAL] ID properti tidak ditemukan.")


def tampilkan_kamar(id_properti):
    data = [
        k for k in baca_kamar()
        if k.get("id_properti", "").lower() == id_properti.lower()
    ]

    print("\n========== DAFTAR KAMAR ==========")

    if not data:
        print("Belum ada kamar di properti ini.")
        return False

    print(f"{'NO KAMAR':<15}{'TIPE':<18}{'HARGA SEWA':<18}{'STATUS':<15}")
    print("-" * 66)

    for k in data:
        print(
            f"{k['nomor_kamar']:<15}"
            f"{k['tipe_kamar']:<18}"
            f"{k['harga_sewa']:<18}"
            f"{k['status_ketersediaan']:<15}"
        )

    return True


def tambah_penghuni():
    while True:
        print("\n========== TAMBAH DATA PENGHUNI ==========")

        properti = pilih_properti()

        if properti is None:
            return

        id_properti = properti["id_properti"]

        if not tampilkan_kamar(id_properti):
            input("\nTekan Enter untuk kembali...")
            return

        data = baca_penghuni()

        nama = input("\nNama lengkap: ").strip()
        if not nama:
            print("[GAGAL] Nama wajib diisi.")
            continue

        no_hp = input("Nomor HP: ").strip()
        if not no_hp.isdigit() or len(no_hp) > 15:
            print("[GAGAL] Nomor HP harus berupa angka dan maksimal 15 digit.")
            continue

        ktp = input("Nomor KTP: ").strip()

        if not ktp.isdigit() or len(ktp) != 16:
            print("[GAGAL] Nomor KTP harus terdiri dari 16 digit.")
            continue

        if any(p.get("ktp", "") == ktp for p in data):
            print("[GAGAL] Nomor KTP sudah terdaftar.")
            continue

        jenis_kelamin = input("Jenis kelamin (L/P): ").strip().upper()

        if jenis_kelamin not in ["L", "P"]:
            print("[GAGAL] Masukkan L atau P.")
            continue

        alamat_asal = input("Alamat asal: ").strip()

        if not alamat_asal:
            print("[GAGAL] Alamat asal wajib diisi.")
            continue

        while True:
            no_kamar = input("\nNomor kamar (0 untuk batal): ").strip()

            if no_kamar == "0":
                break

            if kamar_tersedia(no_kamar, id_properti):
                break

            print("[GAGAL] Kamar tidak ditemukan atau sudah terisi.")
            tampilkan_kamar(id_properti)

        if no_kamar == "0":
            return

        tanggal_masuk = input("Tanggal masuk (YYYY-MM-DD): ").strip()

        if not tanggal_valid(tanggal_masuk):
            print("[GAGAL] Format tanggal tidak valid.")
            continue

        if datetime.strptime(tanggal_masuk, "%Y-%m-%d").date() < datetime.today().date():
            print("[GAGAL] Tanggal masuk tidak boleh sebelum hari ini.")
            continue

        penghuni_baru = {
            "id_penghuni": generate_id(),
            "nama": nama,
            "no_hp": no_hp,
            "ktp": ktp,
            "jenis_kelamin": "Laki-laki" if jenis_kelamin == "L" else "Perempuan",
            "alamat_asal": alamat_asal,
            "id_properti": id_properti,
            "no_kamar": no_kamar,
            "tanggal_masuk": tanggal_masuk,
            "tanggal_keluar": "",
            "status": "Aktif"
        }

        data.append(penghuni_baru)
        simpan_penghuni(data)
        ubah_status_kamar(no_kamar, id_properti, "Terisi")

        print("\n[SUKSES] Data penghuni berhasil ditambahkan.")
        print(f"ID Penghuni : {penghuni_baru['id_penghuni']}")
        print(f"Nama        : {nama}")
        print(f"Properti    : {properti['nama_kos']}")
        print(f"Nomor Kamar : {no_kamar}")

        ulang = input("\nTambah penghuni lagi? (y/n): ").strip().lower()

        if ulang != "y":
            return
