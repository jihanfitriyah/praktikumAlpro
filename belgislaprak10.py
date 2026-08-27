print("=== PROGRAM ANALISIS TEKS ===")

# Fungsi untuk menganalisis teks
def analyze_text(teks):
    total_kata = len(teks.split()) # menghitung jumlah kata dengan split ()
    total_karakter = len(teks) # menghitung semua karakter termasuk spasi

    vokal = "aiueoAIUEO"
    total_vokal = 0
    total_konsonan = 0

    for char in teks:
        if char.isalpha():  # hanya huruf
            if char in vokal:
                total_vokal += 1
            else:
                total_konsonan += 1

    return total_kata, total_karakter, total_vokal, total_konsonan

# Input teks dari pengguna
teks = input("Masukkan teks: ")

# Panggil fungsi
kata, karakter, vokal, konsonan = analyze_text(teks)

# Tampilkan hasil
print(f"Jumlah kata: {kata}")
print(f"Jumlah karakter: {karakter}")
print(f"Jumlah vokal: {vokal}")
print(f"Jumlah konsonan: {konsonan}")
