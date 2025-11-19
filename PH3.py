def hitung_genap_ganjil():
    angka_list = []
    
    print("Masukkan 5 angka:")
    for i in range(1, 6):
        while True:
            try:
                angka = int(input(f"Angka ke-{i}: "))
                angka_list.append(angka)
                break
            except ValueError:
                print("Input tidak valid. Masukkan angka integer.")

    jumlah_genap = 0
    jumlah_ganjil = 0
    
    for angka in angka_list:
        if angka % 2 == 0:
            jumlah_genap += 1
        else:
            jumlah_ganjil += 1
            
    print(f"\nDaftar Angka: {angka_list}")
    print(f"Jumlah angka genap: {jumlah_genap}")
    print(f"Jumlah angka ganjil: {jumlah_ganjil}")

# --- PANGGIL FUNGSI AGAR PROGRAM BISA DIJALANKAN ---
hitung_genap_ganjil()