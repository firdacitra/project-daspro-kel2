
from create import tambah_properti
from read import tampilkan_properti
from update import ubah_properti
from delete import hapus_properti


def menu_properti():
    while True:
        print("\n=====================================")
        print("          DATA PROPERTI KOS")
        print("=====================================")
        print("1. Tambah Properti")
        print("2. Lihat Semua Properti")
        print("3. Ubah Properti")
        print("4. Hapus Properti")
        print("0. Kembali ke dashboard")
        print("=====================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_properti()

        elif pilihan == "2":
            tampilkan_properti()

        elif pilihan == "3":
            ubah_properti()

        elif pilihan == "4":
            hapus_properti()

        elif pilihan == "0":
            print("Kembali ke dashboard...")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu_properti()
