print("===PROGRAM KONVERSI SATUAN===")
print("1.Panjang")
print("2.Berat")
print("3.Volume")

#Pilihan jenis konversi
pilihan = input("Pilih jenis konversi(1/2/3)")

#Data semua satuan
data = {
    "1":{"nama":"Panjang","satuan":{"m":1,"cm":0.01,"mm":0.001,"km":1000}},
    "2":{"nama":"Berat","satuan":{"kg":1,"g":0.001,"mg":0.000001}},
    "3":{"nama":"Volume","satuan":{"liter":1,"ml":0.001}}
}

# Ambil data sesuai pilihan
pilih = data[pilihan]

print("\nJenis koversi:",pilih["nama"])
print("Satuan yang tersedia:",",".join(pilih["satuan"].keys()))

# Bagian input
nilai = float(input("\nMasukkan angka yang akan dikonversi:"))
dari = input("ubah dari satuan:")
ke = input("ke satuan:")

# Proses konversi
hasil = nilai*pilih["satuan"][dari]/pilih["satuan"][ke]

# Tampilkan hasil
print("\nHasil konversi:",nilai,dari,"=",hasil,ke)