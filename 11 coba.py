menu = {
    "margherita"  : 50000,
    "pepperoni"   : 60000,
    "meat lovers" : 75000
}

print("="*50)
print("              TOKO PIZZA NYUM NYUM")
print("="*50)


while True:
    total = 0
    print(" Menu : MARGHERITA, PEPPERONI, MEAT LOVERS")
    pesanan = input("Silahkan Pilih Pizza Anda(atau ketik 'done'): ").lower()
    if pesanan == "done" :
        break

    if pesanan not in menu:
        print("Menu Tidak Tersedia Silahkan Pilih Menu Yang Tersedia")
        continue
    total += menu[pesanan]
    print (f"Ditambahkan! Subtotal: Rp {total:,}")
    print (f"\nTotal Trannsaksi: Rp {total:,}")
        
    ulang= input ("Apakah Anda Ingin Membeli Lagi?(y/n) : ")
    if ulang.lower() != 'y':
        break 

print ("\n 🙏🏻Terimakasih Sudah Berbelanja Disini🙏🏻")

