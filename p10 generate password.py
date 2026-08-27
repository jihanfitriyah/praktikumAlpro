import random
import string

print ("=== GENERATOR PASSWORD ===")

# TODO: Input kriteria
panjang = int(input("Panjang password (6-20): "))
jumlah = int(input("Berapa password yang dibuat: "))

# TODO: Validasi panjang
if not (6 <= panjang <= 20):
    print("Panjang password harus 6-20 karakter!")
else:
    # TODO: Karakter yang bisa digunakan
    huruf_kecil = string.ascii_lowercase
    huruf_besar = string.ascii_uppercase
    angka = string.digits
    simbol = string.punctuation
    semua_karakter = huruf_kecil + huruf_besar + angka + simbol
    print(f"\n{jumlah} Password dengan panjang {panjang} karakter:")
    print("-" * 50)
    
    # TODO: Generate password
    for i in range(jumlah):
        password = ""
        # Pastikan ada minimal 1 dari setiap jenis karakter
        password += random.choice(huruf_kecil)
        password += random.choice(huruf_besar)
        password += random.choice(angka)
        password += random.choice(simbol)
        # Sisa karakter random
        for a in range(panjang - 4):
            password += random.choice(semua_karakter)
        # Acak urutan karakter
        password_list = list(password)
        random.shuffle(password_list)
        password_final = ''.join(password_list)
        print(f"{i + 1}. {password_final}")