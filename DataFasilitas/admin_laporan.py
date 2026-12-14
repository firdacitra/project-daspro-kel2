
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

FOLDER = Path(__file__).resolve().parent

FILE_LAPORAN = FOLDER / "laporan_fasilitas.csv"
FILE_FASILITAS = FOLDER / "fasilitas.csv"
FILE_PENGHUNI = FOLDER.parent / "DataPenghuni" / "data_penghuni.csv"
FILE_KAMAR = FOLDER.parent / "DataKamar" / "kamar.csv"

KOLOM_LAPORAN = [
    "id_laporan",
    "id_fasilitas",
    "id_penghuni",
    "tanggal_laporan",
    "deskripsi",
    "status",
    "catatan_admin"
]

KOLOM_FASILITAS = [
    "id_fasilitas",
    "id_properti",
    "id_kamar",
    "nama_fasilitas",
    "lokasi",
    "jumlah_unit",
    "kondisi",
    "status"
]


def baca_csv(file_path):
    if not file_path.exists() or file_path.stat().st_size == 0:
        return []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def baca_laporan():
    return baca_csv(FILE_LAPORAN)


def simpan_laporan(data):
    with open(FILE_LAPORAN, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_LAPORAN,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


def baca_fasilitas():
    return baca_csv(FILE_FASILITAS)


def simpan_fasilitas(data):
    with open(FILE_FASILITAS, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_FASILITAS,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(data)


def cari_data(data, kolom, nilai):
    for item in data:
        if item.get(kolom, "").strip() == str(nilai).strip():
            return item

    return None


def cari_fasilitas(id_fasilitas):
    data = baca_fasilitas()

    return cari_data(
        data,
        "id_fasilitas",
        id_fasilitas
    )


def nama_fasilitas(id_fasilitas):
    fasilitas = cari_fasilitas(id_fasilitas)

    if fasilitas:
        return fasilitas.get("nama_fasilitas", "-")

    return "Data fasilitas tidak ditemukan"


def nama_penghuni(id_penghuni):
    data = baca_csv(FILE_PENGHUNI)

    penghuni = cari_data(
        data,
        "id_penghuni",
        id_penghuni
    )

    if penghuni:
        return penghuni.get("nama", "-")

    return "Data penghuni tidak ditemukan"


def informasi_lokasi(id_fasilitas):
    fasilitas = cari_fasilitas(id_fasilitas)

    if not fasilitas:
        return "Tidak ditemukan", "Tidak ditemukan"

    id_properti = fasilitas.get("id_properti", "")
    id_kamar = fasilitas.get("id_kamar", "")

    data_kamar = baca_csv(FILE_KAMAR)

    kamar = cari_data(
        data_kamar,
        "id_kamar",
        id_kamar
    )

    if kamar:
        nomor = kamar.get("nomor_kamar", "-")
    else:
        nomor = "Tidak ditemukan"

    return id_properti, nomor


def tampilkan_tabel_laporan(data):
    if not data:
        print("\nBelum ada laporan kerusakan.")
        return

    print("\n" + "=" * 115)
    print(
        f"{'ID Laporan':<13}"
        f"{'ID Fasilitas':<15}"
        f"{'Nama Fasilitas':<23}"
        f"{'Kamar':<10}"
        f"{'ID Penghuni':<15}"
        f"{'Tanggal':<15}"
        f"{'Status'}"
    )
    print("-" * 115)

    for laporan in data:
        id_fasilitas = laporan.get("id_fasilitas", "")
        _, nomor = informasi_lokasi(id_fasilitas)

        print(
            f"{laporan.get('id_laporan', ''):<13}"
            f"{id_fasilitas:<15}"
            f"{nama_fasilitas(id_fasilitas):<23}"
            f"{nomor:<10}"
            f"{laporan.get('id_penghuni', ''):<15}"
            f"{laporan.get('tanggal_laporan', ''):<15}"
            f"{laporan.get('status', '')}"
        )

    print("=" * 115)
    print(f"Total laporan: {len(data)}")


def tampilkan_detail(laporan):
    id_fasilitas = laporan.get("id_fasilitas", "")
    fasilitas = cari_fasilitas(id_fasilitas)

    id_properti, nomor = informasi_lokasi(id_fasilitas)

    print("\n========== DETAIL LAPORAN KERUSAKAN ==========")
    print(f"ID Laporan       : {laporan.get('id_laporan', '')}")
    print(f"ID Fasilitas     : {id_fasilitas}")
    print(f"Nama Fasilitas   : {nama_fasilitas(id_fasilitas)}")
    print(f"ID Properti      : {id_properti}")
    print(f"Nomor Kamar      : {nomor}")
    print(f"ID Penghuni      : {laporan.get('id_penghuni', '')}")
    print(f"Nama Penghuni    : {nama_penghuni(laporan.get('id_penghuni', ''))}")
    print(f"Tanggal Laporan  : {laporan.get('tanggal_laporan', '')}")
    print(f"Deskripsi        : {laporan.get('deskripsi', '')}")
    print(f"Status           : {laporan.get('status', '')}")
    print(f"Catatan Admin    : {laporan.get('catatan_admin', '')}")

    if fasilitas:
        print(f"Kondisi Fasilitas: {fasilitas.get('kondisi', '-')}")
    else:
        print("Kondisi Fasilitas: Data fasilitas tidak ditemukan")


def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).strip().lower()

        if jawaban in ["y", "n"]:
            return jawaban

        print("[GAGAL] Masukkan y atau n.")


def pilih_laporan(data):
    while True:
        id_laporan = input(
            "\nMasukkan ID laporan (0 untuk kembali): "
        ).strip().upper()

        if id_laporan == "0":
            return None

        laporan = cari_data(
            data,
            "id_laporan",
            id_laporan
        )

        if laporan:
            return laporan

        print("[GAGAL] ID laporan tidak ditemukan.")


def input_catatan(wajib=False):
    while True:
        catatan = input("Catatan admin: ").strip()

        if catatan or not wajib:
            return catatan

        print("[GAGAL] Catatan wajib diisi.")


def pilih_kondisi():
    kondisi = [
        "Baik",
        "Rusak Ringan",
        "Rusak Berat",
        "Perlu Diganti"
    ]

    print("\nPILIH KONDISI FASILITAS")
    for nomor, item in enumerate(kondisi, 1):
        print(f"{nomor}. {item}")

    while True:
        pilihan = input("Pilih kondisi: ").strip()

        if pilihan.isdigit():
            nomor = int(pilihan)

            if 1 <= nomor <= len(kondisi):
                return kondisi[nomor - 1]

        print("[GAGAL] Pilihan tidak valid.")


def ubah_kondisi_fasilitas(id_fasilitas, kondisi_baru):
    data = baca_fasilitas()

    fasilitas = cari_data(
        data,
        "id_fasilitas",
        id_fasilitas
    )

    if not fasilitas:
        print("[GAGAL] Data fasilitas tidak ditemukan.")
        return False

    fasilitas["kondisi"] = kondisi_baru
    simpan_fasilitas(data)

    return True


def simpan_perubahan(data, laporan, status_baru, catatan):
    id_laporan = laporan.get("id_laporan", "")

    for item in data:
        if item.get("id_laporan", "") == id_laporan:
            item["status"] = status_baru
            item["catatan_admin"] = catatan
            break

    simpan_laporan(data)


def proses_laporan():
    while True:
        data = baca_laporan()

        if not data:
            print("\nBelum ada laporan kerusakan.")
            return

        tampilkan_tabel_laporan(data)

        laporan = pilih_laporan(data)

        if laporan is None:
            return

        tampilkan_detail(laporan)

        status = laporan.get("status", "").strip()
        id_fasilitas = laporan.get("id_fasilitas", "")

        if status == "Menunggu Konfirmasi":
            print("\n1. Setujui Laporan")
            print("2. Tolak Laporan")
            print("0. Kembali")

            pilihan = input("Pilih tindakan: ").strip()

            if pilihan == "1":
                fasilitas = cari_fasilitas(id_fasilitas)

                if not fasilitas:
                    print("[GAGAL] Fasilitas yang dilaporkan tidak ditemukan.")
                    input("\nTekan Enter untuk melanjutkan...")
                    continue

                if konfirmasi("Setujui laporan ini? (y/n): ") == "y":
                    kondisi_baru = pilih_kondisi()

                    print(
                        f"\nKondisi fasilitas akan diubah menjadi: "
                        f"{kondisi_baru}"
                    )

                    if konfirmasi("Simpan perubahan? (y/n): ") == "y":
                        catatan = input_catatan()

                        try:
                            berhasil = ubah_kondisi_fasilitas(
                                id_fasilitas,
                                kondisi_baru
                            )

                            if berhasil:
                                simpan_perubahan(
                                    data,
                                    laporan,
                                    "Disetujui",
                                    catatan
                                )

                                print("\n[SUKSES] Laporan berhasil disetujui.")
                                print(
                                    "[SUKSES] Kondisi fasilitas berhasil diperbarui."
                                )

                        except (OSError, csv.Error) as error:
                            print(f"\n[GAGAL] Penyimpanan gagal: {error}")

            elif pilihan == "2":
                if konfirmasi("Tolak laporan ini? (y/n): ") == "y":
                    catatan = input_catatan(wajib=True)

                    try:
                        simpan_perubahan(
                            data,
                            laporan,
                            "Ditolak",
                            catatan
                        )

                        print("\n[SUKSES] Laporan berhasil ditolak.")

                    except (OSError, csv.Error) as error:
                        print(f"\n[GAGAL] Penyimpanan gagal: {error}")

            elif pilihan == "0":
                continue

            else:
                print("[GAGAL] Pilihan tidak valid.")

        elif status == "Disetujui":
            print("\n1. Mulai Perbaikan")
            print("0. Kembali")

            pilihan = input("Pilih tindakan: ").strip()

            if pilihan == "1":
                if konfirmasi("Mulai proses perbaikan? (y/n): ") == "y":
                    catatan = input_catatan()

                    try:
                        simpan_perubahan(
                            data,
                            laporan,
                            "Sedang Diperbaiki",
                            catatan
                        )

                        print("\n[SUKSES] Status diperbarui.")

                    except (OSError, csv.Error) as error:
                        print(f"\n[GAGAL] Penyimpanan gagal: {error}")

            elif pilihan != "0":
                print("[GAGAL] Pilihan tidak valid.")

        elif status == "Sedang Diperbaiki":
            print("\n1. Tandai Selesai")
            print("0. Kembali")

            pilihan = input("Pilih tindakan: ").strip()

            if pilihan == "1":
                if konfirmasi("Tandai perbaikan selesai? (y/n): ") == "y":
                    kondisi_baru = pilih_kondisi()

                    print(
                        f"\nKondisi akhir fasilitas: {kondisi_baru}"
                    )

                    if konfirmasi("Selesaikan laporan ini? (y/n): ") == "y":
                        catatan = input_catatan()

                        try:
                            berhasil = ubah_kondisi_fasilitas(
                                id_fasilitas,
                                kondisi_baru
                            )

                            if berhasil:
                                simpan_perubahan(
                                    data,
                                    laporan,
                                    "Selesai",
                                    catatan
                                )

                                print("\n[SUKSES] Perbaikan telah ditandai selesai.")
                                print(
                                    "[SUKSES] Kondisi akhir fasilitas berhasil disimpan."
                                )

                        except (OSError, csv.Error) as error:
                            print(f"\n[GAGAL] Penyimpanan gagal: {error}")

            elif pilihan != "0":
                print("[GAGAL] Pilihan tidak valid.")

        else:
            print("\nLaporan ini sudah tidak dapat diproses lagi.")

        input("\nTekan Enter untuk melanjutkan...")


def menu_laporan_admin():
    cek_akses("admin")
    while True:
        print("\n========== MANAJEMEN LAPORAN KERUSAKAN ==========")
        print("1. Lihat Semua Laporan")
        print("2. Lihat Laporan Menunggu Konfirmasi")
        print("3. Lihat Laporan Disetujui")
        print("4. Lihat Laporan Sedang Diperbaiki")
        print("5. Lihat Laporan Selesai")
        print("6. Lihat Laporan Ditolak")
        print("7. Proses Laporan")
        print("0. Kembali ke Menu Fasilitas")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_tabel_laporan(baca_laporan())
            input("\nTekan Enter untuk kembali...")

        elif pilihan in ["2", "3", "4", "5", "6"]:
            daftar_status = {
                "2": "Menunggu Konfirmasi",
                "3": "Disetujui",
                "4": "Sedang Diperbaiki",
                "5": "Selesai",
                "6": "Ditolak"
            }

            status_pilihan = daftar_status[pilihan]

            hasil = [
                laporan for laporan in baca_laporan()
                if laporan.get("status", "").strip() == status_pilihan
            ]

            tampilkan_tabel_laporan(hasil)
            input("\nTekan Enter untuk kembali...")

        elif pilihan == "7":
            proses_laporan()

        elif pilihan == "0":
            return

        else:
            print("[GAGAL] Pilihan tidak valid.")


if __name__ == "__main__":
    menu_laporan_admin()
