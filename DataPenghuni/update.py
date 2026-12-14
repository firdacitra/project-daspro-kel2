
# ===== PEMBATASAN AKSES (SESSION) =====
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from session import cek_akses

if __name__ == "__main__":
    cek_akses("admin")
# ======================================

from helper import (
    baca_penghuni,
    simpan_penghuni,
    baca_properti,
    baca_kamar,
    kamar_tersedia,
    ubah_status_kamar,
    tampilkan_tabel_penghuni
)


def input_konfirmasi(pesan):
    while True:
        pilihan = input(pesan).strip().lower()

        if pilihan in ["y", "n"]:
            return pilihan

        print("[GAGAL] Masukkan y atau n.")


def pilih_penghuni(data):
    while True:
        id_cari = input(
            "\nMasukkan ID penghuni (0 untuk kembali): "
        ).strip()

        if id_cari == "0":
            return None

        penghuni = next(
            (
                p for p in data
                if p.get("id_penghuni", "").strip().lower()
                == id_cari.lower()
            ),
            None
        )

        if penghuni is None:
            print("[GAGAL] ID penghuni tidak ditemukan.")
            continue

        if penghuni.get("status", "").strip().lower() != "aktif":
            print("[GAGAL] Penghuni tidak aktif tidak dapat diubah.")
            continue

        return penghuni


def input_nama(nama_lama):
    while True:
        nama = input(
            f"Nama lengkap [{nama_lama}]: "
        ).strip()

        if not nama:
            return nama_lama

        return nama


def input_no_hp(no_hp_lama):
    while True:
        no_hp = input(
            f"Nomor HP [{no_hp_lama}]: "
        ).strip()

        if not no_hp:
            return no_hp_lama

        if not no_hp.isdigit():
            print("[GAGAL] Nomor HP harus berupa angka.")
            continue

        if not 11 <= len(no_hp) <= 13:
            print("[GAGAL] Nomor HP harus terdiri dari 11–13 digit.")
            continue

        return no_hp


def input_ktp(ktp_lama, data, id_penghuni):
    while True:
        ktp = input(
            f"Nomor KTP [{ktp_lama}]: "
        ).strip()

        if not ktp:
            return ktp_lama

        if not ktp.isdigit() or len(ktp) != 16:
            print("[GAGAL] Nomor KTP harus tepat 16 digit.")
            continue

        duplikat = any(
            p.get("ktp", "").strip() == ktp
            and p.get("id_penghuni", "").strip() != id_penghuni
            for p in data
        )

        if duplikat:
            print("[GAGAL] Nomor KTP sudah digunakan penghuni lain.")
            continue

        return ktp


def input_alamat(alamat_lama):
    alamat = input(
        f"Alamat asal [{alamat_lama}]: "
    ).strip()

    return alamat if alamat else alamat_lama


def input_jenis_kelamin(jk_lama):
    while True:
        jk = input(
            f"Jenis kelamin (L/P) [{jk_lama}]: "
        ).strip().upper()

        if not jk:
            return jk_lama

        if jk == "L":
            return "Laki-laki"

        if jk == "P":
            return "Perempuan"

        print("[GAGAL] Masukkan L atau P.")


def pilih_properti():
    data_properti = baca_properti()

    if not data_properti:
        print("[GAGAL] Belum ada data properti.")
        return None

    print("\n========== DAFTAR PROPERTI ==========")

    for properti in data_properti:
        print(
            f"{properti.get('id_properti', '')} - "
            f"{properti.get('nama_kos', '')}"
        )

    while True:
        id_properti = input(
            "\nPilih ID properti (0 untuk batal): "
        ).strip()

        if id_properti == "0":
            return None

        properti = next(
            (
                p for p in data_properti
                if p.get("id_properti", "").strip().lower()
                == id_properti.lower()
            ),
            None
        )

        if properti:
            return properti

        print("[GAGAL] Properti tidak ditemukan.")


def pilih_kamar_baru(id_properti):
    while True:
        data_kamar = [
            k for k in baca_kamar()
            if k.get("id_properti", "").strip().lower()
            == id_properti.strip().lower()
        ]

        print("\n========== DAFTAR KAMAR ==========")

        if not data_kamar:
            print("Belum ada kamar di properti ini.")
            return None

        print(
            f"{'NO KAMAR':<15}"
            f"{'TIPE':<18}"
            f"{'STATUS':<15}"
        )
        print("-" * 48)

        for kamar in data_kamar:
            print(
                f"{kamar.get('nomor_kamar', ''):<15}"
                f"{kamar.get('tipe_kamar', ''):<18}"
                f"{kamar.get('status_ketersediaan', ''):<15}"
            )

        no_kamar = input(
            "\nNomor kamar baru (0 untuk batal): "
        ).strip()

        if no_kamar == "0":
            return None

        if kamar_tersedia(no_kamar, id_properti):
            return no_kamar

        print("[GAGAL] Kamar tidak ditemukan atau sudah terisi.")


def pindah_kamar(penghuni):
    if input_konfirmasi(
        "\nPindah kamar? (y/n): "
    ) == "n":
        return None

    properti = pilih_properti()

    if properti is None:
        return None

    id_properti_baru = properti["id_properti"]
    no_kamar_baru = pilih_kamar_baru(id_properti_baru)

    if no_kamar_baru is None:
        return None

    kamar_lama = penghuni.get("no_kamar", "")
    properti_lama = penghuni.get("id_properti", "")

    kamar_sama = (
        no_kamar_baru.strip().lower() == kamar_lama.strip().lower()
        and id_properti_baru.strip().lower()
        == properti_lama.strip().lower()
    )

    return {
        "id_properti": id_properti_baru,
        "no_kamar": no_kamar_baru,
        "kamar_lama": kamar_lama,
        "properti_lama": properti_lama,
        "kamar_sama": kamar_sama
    }


def ubah_penghuni():
    while True:
        data = baca_penghuni()

        print("\n========== UBAH DATA PENGHUNI ==========")
        tampilkan_tabel_penghuni(data)

        if not data:
            input("\nTekan Enter untuk kembali...")
            return

        penghuni = pilih_penghuni(data)

        if penghuni is None:
            return

        # Salin data agar perubahan belum langsung diterapkan
        data_lama = penghuni.copy()
        data_baru = penghuni.copy()

        print("\nKosongkan input jika tidak ingin mengubah data.")

        data_baru["nama"] = input_nama(
            data_baru.get("nama", "")
        )

        data_baru["no_hp"] = input_no_hp(
            data_baru.get("no_hp", "")
        )

        data_baru["ktp"] = input_ktp(
            data_baru.get("ktp", ""),
            data,
            data_baru.get("id_penghuni", "")
        )

        data_baru["jenis_kelamin"] = input_jenis_kelamin(
            data_baru.get("jenis_kelamin", "")
        )

        data_baru["alamat_asal"] = input_alamat(
            data_baru.get("alamat_asal", "")
        )

        pindah = pindah_kamar(data_baru)

        if pindah is not None:
            data_baru["id_properti"] = pindah["id_properti"]
            data_baru["no_kamar"] = pindah["no_kamar"]

        print("\n========== PERUBAHAN DATA ==========")
        tampilkan_tabel_penghuni([data_baru])

        if input_konfirmasi(
            "\nSimpan perubahan data? (y/n): "
        ) == "n":
            print("Perubahan dibatalkan.")
            continue

        # Pastikan kamar baru masih tersedia sebelum perubahan disimpan
        if pindah is not None and not pindah["kamar_sama"]:
            if not kamar_tersedia(
                pindah["no_kamar"],
                pindah["id_properti"]
            ):
                print("[GAGAL] Kamar baru sudah tidak tersedia.")
                continue

        # Terapkan perubahan data penghuni
        indeks = data.index(penghuni)
        data[indeks] = data_baru

        try:
            simpan_penghuni(data)
        except OSError as error:
            print(f"[GAGAL] Data penghuni tidak tersimpan: {error}")
            continue

        # Perbarui status kamar jika penghuni pindah
        if pindah is not None and not pindah["kamar_sama"]:
            status_lama = ubah_status_kamar(
                pindah["kamar_lama"],
                pindah["properti_lama"],
                "Tersedia"
            )

            status_baru = ubah_status_kamar(
                pindah["no_kamar"],
                pindah["id_properti"],
                "Terisi"
            )

            if not status_lama or not status_baru:
                # Kembalikan data penghuni jika sinkronisasi kamar gagal
                data[indeks] = data_lama
                simpan_penghuni(data)

                print(
                    "[GAGAL] Status kamar tidak berhasil diperbarui. "
                    "Data penghuni dikembalikan."
                )
                continue

        print("\n[SUKSES] Data penghuni berhasil diperbarui.")
        tampilkan_tabel_penghuni([data_baru])

        if input_konfirmasi(
            "\nUbah data penghuni lainnya? (y/n): "
        ) == "n":
            return


if __name__ == "__main__":
    ubah_penghuni()
