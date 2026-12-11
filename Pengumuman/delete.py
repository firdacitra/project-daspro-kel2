from Pengumuman.helper import baca_pengumuman, simpan_pengumuman, konfirmasi
from Pengumuman.read import tampilkan_pengumuman


def hapus_pengumuman():
    tampilkan_pengumuman()

    data = baca_pengumuman()
    if not data:
        return

    id_pengumuman = input("\nMasukkan ID pengumuman (0 untuk kembali): ").strip()

    if id_pengumuman == "0":
        return

    item = next(
        (x for x in data
         if x.get("id_pengumuman", "").upper() == id_pengumuman.upper()),
        None
    )

    if item is None:
        print("[INFO] Pengumuman tidak ditemukan.")
        return

    print("\nJudul:", item.get("judul", "-"))

    if konfirmasi("Yakin ingin menghapus pengumuman ini?"):
        data.remove(item)
        simpan_pengumuman(data)
        print("[BERHASIL] Pengumuman berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")
