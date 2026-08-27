def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Membuat array bilangan prima 1-100
prima = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
target = 71

hasil = binary_search(prima, target)
if hasil != -1:
    print(f"Angka {target} ditemukan di indeks {hasil}")
else:
    print(f"Angka {target} tidak ditemukan")



def cari_mahasiswa(data_list, nama_target):
    hasil_pencarian = []
    for mhs in data_list:
        if nama_target.upper() in mhs["Nama"].upper():
            hasil_pencarian.append(mhs)
    return hasil_pencarian

# Data mahasiswa angkatan 2025
mahasiswa = [
    {"Nim":"2025520025", "Nama":"RIZKA AULIYA"},
    {"Nim":"2025520008", "Nama":"R. MYZAD ASKIN UBAIDILLAH"},
    {"Nim":"2025520074", "Nama":"MUH. ABDULLAH MUKTI "},
    {"Nim":"2025520001", "Nama":"MOH SAHBAAN WILDAN PRATAMA"},
    {"Nim":"2025520038", "Nama":"BELGIS PUTRI A"},
    {"Nim":"2025520012", "Nama":"NAILA INDRIANI KARTIKA SARI"},
    {"Nim":"2025520004", "Nama":"NAUFAL ALIF FARHAN"},
    {"Nim":"2025520054", "Nama":"FARA AMELIA E.O"},
    {"Nim":"2025520010", "Nama":"DINY IRSYADIYATUL I"},
    {"Nim":"2025520033", "Nama":"ABBAD ADIL"},
    {"Nim":"2025520020", "Nama":"AHMAD SAHIR"},
    {"Nim":"2025520006", "Nama":"ACH. FIRMAN YASIN"},
    {"Nim":"2025520045", "Nama":"HAMDAN ROMADHON"},
    {"Nim":"2025520015", "Nama":"NADILA SALWANISYA"},
    {"Nim":"2025520029", "Nama":"LINDA HANITA DEWI"}
]

target_nama = input("Masukkan nama Mahasiswa: ").upper()
hasil = cari_mahasiswa(mahasiswa, target_nama)

if hasil:
    for data in hasil:
        print(f"Ditemukan: NIM {data['Nim']} atas nama {data['Nama']}")
else:
    print("Nama tidak ditemukan")

print ("")
import random
def bubble_sort(arr): # Menggunakan salah satu algoritma Modul 3
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
def binary_search1(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
# 1. Generate 50 angka random
data_random = [random.randint(1, 100) for i in range(50)]
print(f"Data awal: {data_random}")
# 2. Urutkan data (Syarat Binary Search)
data_terurut = bubble_sort(data_random)
print(f"Data terurut: {data_terurut}")
# 3. Cari angka
target_angka = int(input("Masukkan angka berapa yang akan dicari(0-49): ")) # Mengambil salah satu angka yang pasti ada
hasil_idx = binary_search1(data_terurut, target_angka)
print(f"\nMencari angka {target_angka}...")
if hasil_idx != -1:
    print(f"Angka {target_angka} ditemukan di indeks {hasil_idx}")
else:
    print("Angka tidak ditemukan")