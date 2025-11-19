def cek_username():
    # 1. Menerima input username
    username = input("Masukkan username: ")

    if len(username) < 5:
        [span_14](start_span)
        print("Username tidak valid: minimal 5 karakter.") # Sesuai contoh output[span_14](end_span)
    
    elif ' ' in username:
        print("Username tidak valid: tidak boleh mengandung spasi.")
        
    elif not username[0].isalpha():
        print("Username tidak valid: karakter pertama harus huruf.")
        
    else:
        print("Username valid.")

# --- PANGGIL FUNGSI AGAR PROGRAM BISA DIJALANKAN ---
cek_username()