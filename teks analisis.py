# Fungsi untuk menganalisis teks
def analyze_text(teks):
    # .split()menghitung jumlah kata
    total_kata = len(teks.split()) 
    #menghitung semua karakter termasuk spasi
    total_karakter = len(teks)
    vokal = "aiueoAIUEO"  # Daftar huruf vokal besar kecil
    jumlah_vokal = 0
    jumlah_konsonan = 0
# perulangan untuk memeriksa setiap karakter dalam teks
    for char in teks:
        if char.isalpha():    #mengecek apakah karakter huruf A-Z
            if char in vokal: #Jika huruf termasuk vokal
                jumlah_vokal += 1
            else:
                jumlah_konsonan += 1 #Jika huruf konsonan
    # Karakter selain huruf akan diabaikan
    #  Mengembalikan semua hasil sebagai dictionary
    return {
        "kata": total_kata,
        "karakter": total_karakter,
        "vokal": jumlah_vokal,
        "konsonan":jumlah_konsonan
    }

# Program utama
print("=== TEXT ANALYZER ===")
teks_user = input("Masukkan Teks Anda: ")
# Memanggil fungsi analyze_text
hasil = analyze_text(teks_user)
# Menampilkan hasil analisis
print("\n=== HASIL ANALISIS ===")
print(f"Jumlah Kata          : {hasil['kata']}")
print(f"Jumalah Karakter     : {hasil['karakter']}")
print(f"Jumlah huruf vokal   : {hasil['vokal']}")
print(f"Jumlah Konsonan      : {hasil['konsonan']}")




import random  # import random dipakai untuk membuat angka acak

# Fungsi untuk mengecek apakah sebuah angka termasuk bilangan prima
def is_prime(angka):
    if angka < 2:
        return False
    for pembagi in range(2, angka):
        if angka % pembagi == 0:
            return False
    return True

print("\n")
# Mengambil angka random untuk batas awal dan batas akhir
batas_awal = random.randint(1, 19)      # angka random untuk batas awal (1–19)
batas_akhir = random.randint(20, 100)   # angka random untuk batas akhir (20–100)

# Menampilkan seolah-olah user memasukkan angka
print("Masukkan batas awal:", batas_awal)
print("Masukkan batas akhir:", batas_akhir)

print(f"\nBilangan prima dalam range {batas_awal} - {batas_akhir}:")

# Flag untuk mengecek ada tidaknya bilangan prima
ada_bilangan_prima = False

# Mengecek setiap angka dalam rentang
for angka in range(batas_awal, batas_akhir + 1):
    if is_prime(angka):
        print(angka, end=" ")
        ada_bilangan_prima = True

# Jika tidak ada bilangan prima ditemukan
if not ada_bilangan_prima:
    print("Tidak ada bilangan prima dalam rentang tersebut.")
