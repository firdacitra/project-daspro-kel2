
from DataPenghuni.helper import (
    baca_penghuni,
    simpan_penghuni,
    baca_properti,
    baca_kamar,
    kamar_tersedia,
    ubah_status_kamar,
    tampilkan_tabel_penghuni
)


def ubah_penghuni():
    while True:
        data = baca_penghuni()

        print("\n========== UBAH DATA PENGHUNI ==========")
        tampilkan_tabel_penghuni(data)

        if not data:
            input("\nTekan Enter untuk kembali...")
            return

        id_cari = input(
            "\nMasukkan ID penghuni (0 untuk kembali): "
        ).strip()

        if id_cari == "0":
            return

        penghuni = next(
            (
                p for p in data
                if p.get("id_penghuni", "").lower() == id_cari.lower()
            ),
            None
        )

        if penghuni is None:
            print("[GAGAL] ID penghuni tidak ditemukan.")
            continue

        if penghuni.get("status", "").lower() != "aktif":
            print("[GAGAL] Penghuni tidak aktif tidak dapat diubah.")
            continue

        print("\nKosongkan input jika tidak ingin mengubah data.")

        nama = input(f"Nama [{penghuni['nama']}]: ").strip()
        no_hp = input(f"No HP [{penghuni['no_hp']}]: ").strip()
        alamat = input(f"Alamat asal [{penghuni['alamat_asal']}]: ").strip()

        if nama:
            penghuni["nama"] = nama

        if no_hp:
            if not no_hp.isdigit() or len(no_hp) > 15:
                print("[GAGAL] Nomor HP tidak valid.")
                continue
            penghuni["no_hp"] = no_hp

        if alamat:
            penghuni["alamat_asal"] = alamat

        ktp = input(f"No KTP [{penghuni['ktp']}]: ").strip()

        if ktp:
            if not ktp.isdigit() or len(ktp) != 16:
                print("[GAGAL] Nomor KTP harus 16 digit.")
                continue

            duplikat = any(
                p.get("ktp", "") == ktp
                and p.get("id_penghuni") != penghuni["id_penghuni"]
                for p in data
            )

            if duplikat:
                print("[GAGAL] Nomor KTP sudah digunakan.")
                continue

            penghuni["ktp"] = ktp

        jk = input(
            f"Jenis kelamin (L/P) [{penghuni['jenis_kelamin']}]: "
        ).strip().upper()

        if jk:
            if jk not in ["L", "P"]:
                print("[GAGAL] Masukkan L atau P.")
                continue

            penghuni["jenis_kelamin"] = (
                "Laki-laki" if jk == "L" else "Perempuan"
            )

        print("\nApakah ingin memindahkan kamar?")
        pindah = input("Pindah kamar? (y/n): ").strip().lower()

        if pindah == "y":
            properti_list = baca_properti()

            if not properti_list:
                print("[GAGAL] Belum ada properti.")
                continue

            print("\n========== DAFTAR PROPERTI ==========")
            for p in properti_list:
                print(f"{p['id_properti']} - {p['nama_kos']}")

            id_properti = input("\nPilih ID properti: ").strip()

            properti = next(
                (
                    p for p in properti_list
                    if p["id_properti"].lower() == id_properti.lower()
                ),
                None
            )

            if properti is None:
                print("[GAGAL] Properti tidak ditemukan.")
                continue

            kamar_list = [
                k for k in baca_kamar()
                if k.get("id_properti", "").lower() == id_properti.lower()
            ]

            print("\n========== DAFTAR KAMAR ==========")

            for k in kamar_list:
                print(
                    f"{k['nomor_kamar']} - "
                    f"{k['tipe_kamar']} - "
                    f"{k['status_ketersediaan']}"
                )

            no_kamar = input("\nNomor kamar baru: ").strip()

            kamar_lama = penghuni["no_kamar"]
            properti_lama = penghuni["id_properti"]

            kamar_sama = (
                no_kamar.lower() == kamar_lama.lower()
                and id_properti.lower() == properti_lama.lower()
            )

            if not kamar_sama and not kamar_tersedia(no_kamar, id_properti):
                print("[GAGAL] Kamar tidak tersedia.")
                continue

            penghuni["id_properti"] = id_properti
            penghuni["no_kamar"] = no_kamar

            if not kamar_sama:
                ubah_status_kamar(
                    kamar_lama, properti_lama, "Tersedia"
                )
                ubah_status_kamar(
                    no_kamar, id_properti, "Terisi"
                )

        simpan_penghuni(data)

        print("\n[SUKSES] Data penghuni berhasil diperbarui.")
        tampilkan_tabel_penghuni([penghuni])

        ulang = input("\nUbah data lainnya? (y/n): ").strip().lower()

        if ulang != "y":
            return
