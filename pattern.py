print("=== PATTERN PRINTING ===")
print("1. Segitiga Siku-siku")
print("2. Segitiga Sama Sisi")
print("3. Belah Ketupat")
print("4. Persegi")
pilihan = input("Pilih pattern (1-4): ")
ukuran = int(input("Masukkan ukuran: "))

if pilihan == "1":
    # TODO: Segitiga siku-siku
    print("\nSegitiga Siku-siku:")
    for i in range(ukuran):
        for j in range(i+1):
            print("*", end=" ")
        print()

elif pilihan == "2":
    # TODO: Segitiga sama sisi
    print("\nSegitiga Sama Sisi:")
    for i in range(ukuran):
        # Spasi di depan
        for j in range(i, ukuran):
            print(" ", end=" ")
        for j in range(i):
            print("*", end=" ")
        # Bintang
        for k in range(i+1):
            print("*", end=" ")
        print()

elif pilihan == "3":
    # TODO: belah ketupat
    print("\nBelah Ketupat:")
    for i in range(ukuran-1):
        # Spasi di depan
        for j in range(i, ukuran):
            print(" ", end=" ")
        for j in range(i):
            print("*", end=" ")
        # Bintang
        for j in range(i+1):
            print("*", end=" ")
        print()
    for i in range(ukuran):
        for j in range(i+1):
            print(" ", end=" ")
        for j in range(i,ukuran-1):
            print("*", end=" ")
        # Bintang
        for j in range(i,ukuran):
            print("*", end=" ")
        print() 

elif pilihan == "4":
    # TODO: persegi
    print("\npersegi:")
    for i in range(ukuran):
        for j in range(ukuran):
            print("*", end="  ")
        print()
else:
    print("Pilihan tidak valid!")
