# Loop sederhana 1-5
for i in range(1, 6):
    print(f"Angka: {i}")


# range(stop) - mulai dari 0
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop)
for i in range(2, 8):
    print(i)  # 2, 3, 4, 5, 6, 7

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# range mundur
for i in range(10, 0, -1):
    print(i)  # 10, 9, 8, 7, 6, 5, 4, 3, 2, 1



    # List buah-buahan
buah = ["apel", "jeruk", "pisang", "mangga"]

# Iterasi langsung
for item in buah:
    print(f"Saya suka {item}")

# Dengan index menggunakan enumerate()
for index, item in enumerate(buah):
    print(f"{index + 1}. {item}")

# Dengan range dan len()
for i in range(len(buah)):
    print(f"Buah ke-{i}: {buah[i]}")



nama = "Python"

# Iterasi karakter
for karakter in nama:
    print(karakter)

# Dengan index
for i, karakter in enumerate(nama):
    print(f"Posisi {i}: {karakter}")




mahasiswa = {
    "nama": "Budi",
    "nim": "123456",
    "jurusan": "Informatika",
    "ipk": 3.75
}

# Iterasi key
for key in mahasiswa:
    print(f"{key}: {mahasiswa[key]}")

# Iterasi key-value pairs
for key, value in mahasiswa.items():
    print(f"{key}: {value}")

# Hanya values
for value in mahasiswa.values():
    print(value)



# Tabel perkalian 3x3
for i in range(1, 4):
    for j in range(1, 4):
        hasil = i * j
        print(f"{i} x {j} = {hasil}")
    print()  # Baris kosong setelah setiap i