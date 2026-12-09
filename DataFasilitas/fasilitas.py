
from create import tambah_fasilitas
from read import tampilkan_fasilitas
from update import ubah_fasilitas
from delete import hapus_fasilitas


def menu_fasilitas():
    while True:
        print("\n=====================================")
        print("           FASILITAS KOS")
        print("=====================================")
        print("1. Tambah Fasilitas")
        print("2. Lihat Semua Fasilitas")
        print("3. Ubah Fasilitas")
        print("4. Hapus Fasilitas")
        print("0. Kembali ke dashboard")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_fasilitas()
        elif pilihan == "2":
            tampilkan_fasilitas()
        elif pilihan == "3":
            ubah_fasilitas()
        elif pilihan == "4":
            hapus_fasilitas()
        elif pilihan == "0":
            print("Kembali ke dashboard...")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu_fasilitas()
