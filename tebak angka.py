import random

print("🔐🔎 Selamat datang di Game Tebak Angka! 🔐🔎")
print("Saya sudah memilih angka rahasia antara 1 sampai 10.\n")
#komputer memilih angka rahasia
angka_rahasia = random.randint(1, 10)

# TODO: Input tebakan user
tebakan = int(input("Masukkan tebakan Anda: "))

# TODO: Cek tebakan
if tebakan == angka_rahasia:
    print("🎉 BENAR! Anda menang!")
elif tebakan < angka_rahasia:
    print("📉 Terlalu kecil! Coba angka yang lebih besar")
    tebakan = int(input("Masukkan tebakan kedua Anda: "))
    if tebakan == angka_rahasia:
        print("🎉 BENAR! Anda menang!")
    elif tebakan < angka_rahasia:
        print("📉 Terlalu kecil! Coba angka yang lebih besar")
        tebakan = int(input("Masukkan tebakan terakhir Anda: "))
        if tebakan == angka_rahasia:
            print("🎉 BENAR! Anda menang!")
        else:
            print(f"😅 Salah lagi! Angka yang benar adalah {angka_rahasia}.")
    else:
        print("📈 Terlalu Besar! Coba Lagi")
        tebakan = int(input("Masukkan tebakan terakhir Anda: "))
        if tebakan == angka_rahasia:
            print("🎉 BENAR! Anda menang!")
        else:
         print(f"😅 Salah lagi! Angka yang benar adalah {angka_rahasia}.")
else:
    print("📈 Terlalu besar! Coba angka yang lebih kecil")
    tebakan = int(input("Masukkan tebakan kedua Anda: "))
    if tebakan == angka_rahasia:
        print("🎉 BENAR! Anda menang!")
    elif tebakan < angka_rahasia: 
        print("📉 Terlalu kecil! Coba angka yang lebih besar")
        tebakan = int(input("Masukkan tebakan terakhir Anda: "))
        if tebakan == angka_rahasia:
            print("🎉 BENAR! Anda menang!")
        else:
            print(f"😅 Salah lagi! Angka yang benar adalah {angka_rahasia}.")
    else:
        print("📈 Terlalu besar! Coba angka yang lebih kecil")
        tebakan = int(input("Masukkan tebakan terakhir Anda: "))
        if tebakan == angka_rahasia:
            print("🎉 BENAR! Anda menang!")
        else:
            print(f"😅 Salah lagi! Angka yang benar adalah {angka_rahasia}.")