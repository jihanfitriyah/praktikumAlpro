print("==== KALKULATOR MENU ===")
print("1. Penjumlahan (+)")
print("2. Pengurangan (-)")
print("3. Perkalian (*)")
print("4. Pembagian (/)")

#TODO: Input pilihan dan angka
pilihan = input("Pilih operasi (1/2/3/4): ")
angka1 = float(input("Masukkan angka pertama:"))
angka2 = float(input("Masukkan angka kedua: "))

#TODO: Proses berdasarkan pilihan
if pilihan == "1":
    hasil = angka1 + angka2
    print(f"{angka1} + {angka2} = {hasil}")
elif pilihan == "2":
    hasil = angka1 - angka2
    print(f"{angka1} - {angka2} = {hasil}")
elif pilihan == "3":
    hasil = angka1 * angka2
    print(f"{angka1} * {angka2} = {hasil}")
elif pilihan == "4":
    if angka2 != 0: 
     hasil = angka1 / angka2
     print(f"{angka1} / {angka2} = {hasil}")
    else:
       print("Error: Tidak bisa dibagi dengan nol!")
else:
   print("Pilihan tidak valid!")
