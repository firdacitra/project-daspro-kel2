# DATA OENGHUNI

import csv
import os

FILE_PENGHUNI = 'data_penghuni.csv'

# Dictionary untuk menampung data 
datapenghuni = {}

def muat_data():
    """Membaca data dari CSV ke dalam dictionary saat program jalan."""    
    # Baca data penghuni
    if os.path.exists(FILE_PENGHUNI):
        with open(FILE_PENGHUNI, mode='r', newline='') as f:
            for baris in csv.DictReader(f):
                datapenghuni[baris['id_penghuni']] = baris
                # Jika ada penghuni, otomatis kamarnya jadi Terisi
                if baris['no_kamar'] in datakamar:
                    datakamar[baris['no_kamar']] = "Terisi"

def simpan_data():
    """Menyimpan isi dictionary kembali ke file CSV."""       
    # Simpan penghuni
    with open(FILE_PENGHUNI, mode='w', newline='') as f:
        fieldnames = ['id_penghuni', 'nama', 'no_hp', 'ktp', 'no_kamar']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for data in datapenghuni.values():
            writer.writerow(data)

def jalankan_aplikasi():
    muat_data() 
    
    while True:
        print("\n=== Sistem Teman Kos (Sederhana + CSV) ===")
        print("1. Tambah Penghuni")
        print("2. Lihat Penghuni")
        print("3. Keluar")
        
        pilihan = input("Pilih menu (1/2/3): ")
        
        if pilihan == "1":
            print("\n-- Tambah Penghuni --")
            id_p = input("ID Penghuni (contoh: P-002): ")
            
            if id_p in datapenghuni:
                print("Gagal: ID Penghuni sudah ada!")
                continue
                
            nama = input("Nama: ")
            no_hp = input("No HP: ")
            ktp = input("No KTP: ")
            kamar = input("No Kamar (101/102/103): ")
                
        elif pilihan == "2":
            print("\n-- Data Penghuni --")
            for p in datapenghuni.values():
                print(f"ID: {p['id_penghuni']} | Nama: {p['nama']} | Kamar: {p['no_kamar']}")
                
        elif pilihan == "3":
            print("Keluar dari program. Terima kasih!")
            break
        else:
            print("Pilihan salah, coba lagi.")

if __name__ == "__main__":
    jalankan_aplikasi()
