def hitung_belanja():
    try:
        jumlah_item = int(input("Masukkan jumlah item belanja: "))
    except ValueError:
        print("Input jumlah item harus berupa angka.")
        return

    daftar_harga = []
    
    for i in range(1, jumlah_item + 1):
        while True:
            try:
                harga = int(input(f"Masukkan harga item ke-{i}: ")) 
                daftar_harga.append(harga)
                break
            except ValueError:
                print("Input harga tidak valid. Masukkan angka integer.")

    total_sebelum_diskon = sum(daftar_harga)
    
    diskon_persen = 0
    jumlah_diskon = 0
    
    if total_sebelum_diskon >= 300000:
        diskon_persen = 0.10
        jumlah_diskon = total_sebelum_diskon * diskon_persen
        
    total_akhir = total_sebelum_diskon - jumlah_diskon
    
    print("\nRincian Belanja")
    print(f"Daftar harga: {daftar_harga}")
    print(f"Total sebelum diskon: {total_sebelum_diskon}")
    print(f"Diskon \t\t\t : {int(jumlah_diskon)}")
    
    print(f"Total akhir \t\t : {int(total_akhir)}")

# --- PANGGIL FUNGSI AGAR PROGRAM BISA DIJALANKAN ---
# [span_6](start_span)Contoh output: Total sebelum diskon: 120000[span_6](end_span)[span_7](start_span), Diskon: 0[span_7](end_span)[span_8](start_span), Total akhir: 120000[span_8](end_span)
hitung_belanja()