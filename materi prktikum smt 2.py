#MATERI1111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
# list
nama=["jihan","edo","ubed"]
print("list awal:", nama)
print("Buah Kedua:", nama[1])
# tambah elemen
nama.append("anis")
print("setelah ditambah:", nama)
#hapus elemen
nama.remove("ubed")
print("setelah dihapus;", nama)
# mengubah elemen
nama[2]="alea"
print("setelah diubah:", nama)
#menampilkan data dengan perulangan(data akan di print berurut kebawah)
for n in nama:
    print(n)

#membuat tuple
koordinat = (10,20,30)
print ("Tuple awal:", koordinat) 
#mengakses elemen tuple
print("Sumbu Y:", koordinat[0])

#membuat set (akan ada data double dan yang di cetak hanya 1)
keranjang = {"apel","pisang","jeruk","apel"}
print(keranjang)
#menambah elemen
keranjang.add("mangga")
print("setelah ditambah:", keranjang)
#menghapus elemen
keranjang.remove("mangga")
print("setelah dihapus:", keranjang)
#perulangan set(akan ter print urut ke bawah)
print("Buah dalam keranjang:")
for buah in keranjang:
    print(buah)

#membuat dictionary
mahasiswa = {
    "nama":"jihan",
    "nim":"2025520055",
    "jurusan":"Informatika",
    "ipk":3.6
}
print("Data Mahasiswa:",mahasiswa)

#mengakses nilai menggunakan key
print("nama:",mahasiswa["nama"])

#mengubah nilai
mahasiswa["ipk"]= 3.9
print("ipk mahasiswa baru:", mahasiswa["ipk"])

#menambah pasangan key-value baru
mahasiswa["semester"]=4
print("setelah ditambah semester:", mahasiswa)

# menampilkan data mahasiswa
print("nama :", mahasiswa ['nama'])
print("nim :", mahasiswa ['nim'])
print("jurusan :", mahasiswa ['jurusan'])
print("Ipk :", mahasiswa ['ipk'])
print("Semester :", mahasiswa ['semester'])
print()
#menghapus key-value
del mahasiswa["jurusan"]
print (mahasiswa)
print()

#list+dictionary
mahasiswaa = [
{
    "nama":"jihan",
    "nim":"2025520055",
    "jurusan":"Informatika",
    "ipk":3.6
},{
    "nama":"lulu",
    "nim":"2025520050",
    "jurusan":"Informatika",
    "ipk":3.7
},{
    "nama":"bahlil",
    "nim":"2025520078",
    "jurusan":"Informatika",
    "ipk":2.0
}]
print(mahasiswaa[0])
print(mahasiswaa[1])
print(mahasiswaa[2])
#mengubah nilai
mahasiswaa[2]["ipk"]=2.1
print()
print(mahasiswaa[2])
#menambah key-value baru
mahasiswaa[0]['smt']=2
print()
print(mahasiswaa[0])
#menampilkan data dengan perulangan
for mhs in mahasiswaa:
    print()
    print("nama:", mhs["nama"])
    print("Nim::", mhs["nim"])
    print("Jurusan:", mhs["jurusan"])
    print("Ipk:", mhs["ipk"])
    print()
#menampilkan ipk dari salah satu dict
for mhs in mahasiswaa:
    if mhs["nama"]=="jihan":
        print("IPK:", mhs["ipk"])
        print("NIM:",mhs["nim"])
#cara singkat menampilkan salah satu key-value dari salah satu dict yang ada di dalam list
print(mahasiswaa[1].get("nim"))
#jika ingin 2 key-value
print(mahasiswaa[1].get("nim"),mahasiswaa[2].get("nim"))
print(mahasiswaa[1].get("nim"))

# MATERI 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# 1. Membuat (mendefinisikan) fungsi
def sapa_dunia():
    print("Halo, selamat datang di dunia Python!")
    print("Mari belajar fungsi bersama-sama.")
# 2. Memanggil fungsi
sapa_dunia()
sapa_dunia() # Bisa dipanggil berkali-kali

# 'nama' dan 'waktu' adalah parameter
def sapa_orang(nama, waktu):
    print(f"Selamat {waktu}, {nama}!")
# "Budi" dan "Pagi" adalah argumen
sapa_orang("Budi", "Pagi")
sapa_orang("Siti", "Malam")

def biodata(nama, usia, kota):
    print(f"{nama}, {usia} tahun, dari {kota}")
# Urutan boleh berbeda jika pakai keyword
biodata(kota="Pamekasan", nama="Jihan", usia=19)
biodata("Rini", 25, "pamekasan")#bisa dipanggilberkalikali

def tambah_angka(a, b):
    hasil = a + b
    return hasil
# Memanggil fungsi dan menyimpan kembaliannya di variabel
nilai_total = tambah_angka(10, 5)
print("Hasil penjumlahan:", nilai_total)
# Bisa juga langsung digunakan di dalam operasi lain
print("Jika ditambah 2 lagi, hasilnya:", tambah_angka(10, 5) + 2)

def statistik(data):
    minimum = min(data)
    maksimum = max(data)
    rata = sum(data) / len(data)
    return minimum, maksimum, rata
nilai = [75, 90, 60, 85, 70]
mn, mx, rt = statistik(nilai)
print(f"Min: {mn}, Maks: {mx}, Rata-rata: {rt}")

# 'diskon' memiliki nilai default 10
def hitung_harga(harga_awal, diskon=10):
    potongan = harga_awal * (diskon / 100)
    harga_akhir = harga_awal - potongan
    return harga_akhir
print("Harga normal (diskon default):", hitung_harga(100000))
print("Harga spesial (diskon 50%):", hitung_harga(100000, 50))

def filter_lulus(nilai_arr, batas=75):
    lulus = []
    tidak_lulus = []
    for n in nilai_arr:
        if n >= batas:
            lulus.append(n)
        else:
            tidak_lulus.append(n)
    return lulus, tidak_lulus
nilai = [78, 60, 92, 55, 88, 70]
lulus, gagal = filter_lulus(nilai)
print(f"Lulus : {lulus}")
print(f"Tidak lulus : {gagal}")
print(f"Total lulus : {len(lulus)} dari {len(nilai)} mahasiswa")

keranjang = [
{"barang": "Buku", "harga": 20000, "jumlah": 2},
{"barang": "Pena", "harga": 5000, "jumlah": 3},
{"barang": "Tas", "harga": 150000, "jumlah": 1}
]

#materi 333333333333333333333333333333333333333333333333333333333333333333333333
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
# Setiap pass, elemen terbesar 'naik' ke posisi akhir
# n-i-1 karena i elemen terakhir sudah terurut
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
# Swap: tukar posisi dua elemen
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
# Uji coba
data = [65, 34, 89, 12, 27, 11, 80]
print("Sebelum:", data)
bubble_sort(data)
print("Sesudah:", data)


# Data Awal List of Dictionaries
data_mahasiswa = [
{"nama": "Budi", "nilai": 75},
{"nama": "Fara", "nilai": 90},
{"nama": "belgis", "nilai": 65},
{"nama": "Naila", "nilai": 88},
{"nama": "Jihan", "nilai": 95}
]
# Fungsi Bubble Sort untuk List of Dictionaries (Descending)
def ranking_bubble_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
# Membandingkan 'nilai' pada elemen saat ini dengan elemen di kanannya
# Menggunakan tanda < karena kita ingin Descending (nilai terbesar mengapung ke kiri)
            if data[j]["nilai"] < data[j+1]["nilai"]:
# Swap seluruh isi dictionary (bukan hanya nilainya saja)
                data[j], data[j+1] = data[j+1], data[j]
    return data
# Melakukan pengurutan
data_terurut = ranking_bubble_sort(data_mahasiswa)
# Menampilkan hasil dengan rapi
print("=== DAFTAR PERINGKAT KELAS ===")
# Menggunakan enumerate untuk mendapatkan indeks (dimulai dari 1)
for peringkat, mhs in enumerate(data_terurut, start=1):
    print(f"{peringkat}. {mhs['nama']} - Nilai: {mhs['nilai']}")


def selection_sort(angka):
    n = len(angka)
    for i in range(n):
# Anggap posisi i adalah posisi elemen terkecil
        idx_min = i
# Cari elemen yang lebih kecil dari angka[idx_min]
        for j in range(i + 1, n):
            if angka[j] < angka[idx_min]:
                idx_min = j # update posisi minimum baru
# Tukar elemen minimum ke posisi i
        angka[i], angka[idx_min] = angka[idx_min], angka[i]
    return angka
# Uji coba
data = [64, 25, 12, 22, 11, 90]
print("Sebelum:", data)
selection_sort(data)
print("Sesudah:", data)

def selection_sort(huruf):
    n = len(huruf)
    for i in range(n):
# Anggap posisi i adalah posisi elemen terkecil
        idx_min = i
# Cari elemen yang lebih kecil dari huruf[idx_min]
        for j in range(i + 1, n):
            if huruf[j] < huruf[idx_min]:
                idx_min = j # update posisi minimum baru
# Tukar elemen minimum ke posisi i
        huruf[i], huruf[idx_min] = huruf[idx_min], huruf[i]
    return huruf
# Uji coba
data = ['D', 'a', 'C', 'b', 'E', 'c', 'A', 'Z', 'y', 'X']
print("Sebelum:", data)
selection_sort(data)
print("Sesudah:", data)


#materi 444444444444444444444444444444444444444444444
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i # ditemukan → kembalikan indeks
    return -1 # tidak ditemukan
# Uji coba
data = [15, 3, 42, 8, 27, 61, 9]
target = 27
hasil = linear_search(data, target)
if hasil != -1:
    print(f"Nilai {target} ditemukan di indeks {hasil}")
else:
    print(f"Nilai {target} tidak ditemukan")

def linear_search_semua(arr, target):
    hasil = [] # list untuk menyimpan semua indeks yang cocok
    for i in range(len(arr)):
        if arr[i] == target:
            hasil.append(i) # simpan indeks yang ditemukan
    return hasil # kembalikan semua indeks (list kosong jika tidak ada)
# Uji coba dengan data yang memiliki duplikat
nilai = [85, 70, 90, 85, 75, 85, 60]
target = 85
hasil = linear_search_semua(nilai, target)
if hasil:
    print(f"Nilai {target} ditemukan di indeks: {hasil}")
    print(f"Muncul sebanyak {len(hasil)} kali")
else:
    print(f"Nilai {target} tidak ditemukan")

def cari_mahasiswa(mahasiswa_list, nim_target):
    for i, mhs in enumerate(mahasiswa_list):
        if mhs["nim"] == nim_target:
            return i, mhs # kembalikan indeks dan data mahasiswa
    return -1, None
# Data mahasiswa
mahasiswa = [
    {"nim": "2024001", "nama": "Andi", "nilai": 85},
    {"nim": "2024002", "nama": "Sari", "nilai": 92},
    {"nim": "2024003", "nama": "Budi", "nilai": 78},
    {"nim": "2024004", "nama": "Dewi", "nilai": 88},
]
idx, data = cari_mahasiswa(mahasiswa, "2024003")
if idx != -1:
    print(f"Ditemukan di indeks {idx}:")
    print(f" Nama : {data['nama']}")
    print(f" Nilai: {data['nilai']}")

def binary_search(arr, target):
    low = 0 # batas kiri
    high = len(arr) - 1 # batas kanan
    while low <= high:
        mid = (low + high) // 2 # hitung indeks tengah
        if arr[mid] == target:
            return mid # DITEMUKAN!
        elif arr[mid] < target:
            low = mid + 1 # target di kanan, geser low ke kanan
        else:
            high = mid - 1 # target di kiri, geser high ke kiri

    return -1 # low > high: target tidak ditemukan

# Uji coba
data = [2, 5, 8, 12, 16, 22, 38, 56, 72, 91]
target = 22

hasil = binary_search(data, target)
if hasil != -1:
    print(f"Nilai {target} ditemukan di indeks {hasil}")
else:
    print(f"Nilai {target} tidak ditemukan")

def binary_search_rekursif(arr, target, low, high):
# Basis rekursi: area pencarian habis
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid # DITEMUKAN
    elif arr[mid] < target:
        # Cari di bagian KANAN
        return binary_search_rekursif(arr, target, mid + 1, high)
    else:
        # Cari di bagian KIRI
        return binary_search_rekursif(arr, target, low, mid - 1)
# Penggunaan: low=0, high=len(arr)-1
data = [2, 5, 8, 12, 16, 22, 38, 56, 72, 91]
hasil = binary_search_rekursif(data, 56, 0, len(data)-1)
print(f"Indeks: {hasil}")

import random
def hitung_langkah_linear(arr, target):
    langkah = 0
    for i in range(len(arr)):
        langkah += 1
        if arr[i] == target: return langkah
    return langkah

def hitung_langkah_binary(arr, target):
    low, high, langkah = 0, len(arr)-1, 0
    while low <= high:
        langkah += 1
        mid = (low + high) // 2
        if arr[mid] == target: return langkah
        elif arr[mid] < target: low = mid + 1
        else: high = mid - 1
    return langkah
# Uji dengan berbagai ukuran data
ukuran = [10, 100, 1000, 10000]
print(f"{"Ukuran":>8} | {"Linear":>8} | {"Binary":>8}")
print("-" * 32)
for n in ukuran:
    data = sorted(random.sample(range(n*10), n))
    target = random.choice(data) # pilih target yang pasti ada
    l = hitung_langkah_linear(data, target)
    b = hitung_langkah_binary(data, target)
    print(f"{n:>8} | {l:>8} | {b:>8}")