print("╔" + "═"*90 + "╗")
print("║                     🔢 Selamat Datang Di Tabel Perkalian YaYo🔢                          ║")
print("║  Disini kita Akan Bantu Kamu untuk Menampilkan Perkalian Berapa Yang Ingin Anda Ketahui  ║")
print("║                          Dan Membuat Belajarmu Lebih Mudah✨                             ║")
print("╚" + "═"*90 + "╝") 

angka= int(input("Masukkan Perkalian Angka Berapa Yang Ingin Kamu Ketahui(1-10): "))
if -1 <= angka <=10:
    print(f"Perkalian Angka Sudah Siapp..")
    print("╔" + "═"*18 + "╗")
    print (f"║ 🧮 Perkalian {angka}🧮 ║")
    for i in range (0,11):
        hasil = angka*i
        print(f"║    {angka} x {i:2d} = {hasil:2d}   ║")
    print("╚" + "═"*18 + "╝") 
else:
    print("Pastikan Angka Anda Sesuai!!")