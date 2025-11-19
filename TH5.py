def program_menu_nama_revisi():
    # List untuk menyimpan nama-nama
    daftar_nama = []
    
    while True:
        # Menampilkan Menu sesuai contoh
        print("\nMENU")
        print("1. Tambah nama")
        print("2. Hapus nama")
        print("3. Tampilkan semua nama")
        print("4. Keluar")

        # Menerima pilihan menu
        pilihan = input("Pilih menu (1-4): ").strip() # Gunakan .strip() untuk membersihkan spasi

        # Menggunakan percabangan (if-elif-else) untuk navigasi menu
        if pilihan == '1':
            # Aksi: Tambah nama
            nama = input("Masukkan nama yang ingin ditambahkan: ").strip()
            if nama: # Pastikan nama tidak kosong
                daftar_nama.append(nama)
                print(f"Nama {nama} berhasil ditambahkan.")
            else:
                print("Nama tidak boleh kosong.")
        
        elif pilihan == '2':
            # Aksi: Hapus nama
            if not daftar_nama:
                print("Daftar nama kosong. Tidak ada yang bisa dihapus.")
                continue
                
            nama_hapus = input("Masukkan nama yang ingin dihapus: ").strip()
            
            if nama_hapus in daftar_nama:
                daftar_nama.remove(nama_hapus)
                print(f"Nama {nama_hapus} berhasil dihapus.")
            else:
                print(f"Nama '{nama_hapus}' tidak ditemukan dalam daftar.")
                
        elif pilihan == '3':
            # Aksi: Tampilkan semua nama
            print("\nDaftar Nama")
            if not daftar_nama:
                print("(Kosong)")
            else:
                # Menampilkan daftar nama dengan penomoran sesuai contoh output
                for i, nama in enumerate(daftar_nama, 1):
                    print(f"{i}. {nama}")
                    
        elif pilihan == '4':
            # Aksi: Keluar
            print("Program selesai. Sampai jumpa!")
            break
            
        else:
            # Pilihan tidak valid
            print(f"Pilihan '{pilihan}' tidak valid. Silakan masukkan angka 1 sampai 4.")

# --- PANGGIL FUNGSI AGAR PROGRAM BISA DIJALANKAN ---
program_menu_nama_revisi()