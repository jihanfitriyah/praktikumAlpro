import random 
# Untuk mengaktifkan fitur import
# Fungsi untuk mengecek bilangan prima
def is_prime(angka):
    if angka < 2:
        return False
    for i in range(2, angka):
        if angka % i == 0:
            return False
    return True

# Random batas awal dan akhir
# random.randint untuk pemilihan angka acak dalam rentang tertentu
batas_awal = random.randint(1, 19)
batas_akhir = random.randint(20, 100)

print(f"Batas Awal (random): {batas_awal}")
print(f"Batas Akhir (random): {batas_akhir}")
print("\nBilangan prima dalam rentang tersebut:")

#Tanda bilangan prima yang ditemukan
bilangan_prima = False
#pengecekan angka pada rentang
for angka in range(batas_awal, batas_akhir + 1):
    if is_prime(angka):
        print(angka, end=" ")
        bilangan_prima = True
# Output jika tidak ada bil.prima
if not bilangan_prima:
    print("Tidak Ada bilangan prima dalam rentang tersebut.")