# Tampilan menu utama

def tampilan_menu_utama():
    print("╔" + "═"*90 + "╗")
    print("║                          🍵 Selamat datang di Cafe Do'Shen 🍵                            ║")
    print("║                 ✨ Kopi boleh pahit, yang penting hidup tetap manis ✨                   ║")
    print("╚" + "═"*90 + "╝")
    print("\n  Silahkan pilih jenis makanan/minuman yang kamu inginkan: ")
    print("1. Rice Bowl 🥡")
    print("2. Dessert 🍰")
    print("3. Coffee Drink ☕")
    print("4. Non-Coffee Drink 🥤")

def menu_ricebowl():
    print("\n 🥡 MENU RICEBOWL 🥡")
    print("1. Do'Shen Chicken Katsu Ricebowl🍗 - Rp20.000")
    print("2. Do'Shen Beef Teriyaki Ricebowl🥩 - Rp25.000")
    print("3. Do'Shen Crispy Chiken Sambal Matah Ricebowl🌶️  - Rp18.000")
    print("4. Do'Shen Korean Bulgogi Ricebowl🥢 - Rp27.000")
    pilih = input("Pilih menu rice bowl (1-4): ")
    match pilih: 
        case "1": return ("Do'Shen Chicken Katsu Ricebowl", 20000)
        case "2": return ("Do'Shen Beef Teriyaki Ricebowl", 25000)
        case "3": return ("Do'Shen Crispy Chiken Sambal Matah Ricebowl", 18000)
        case "4": return ("Do'Shen Korean Bulgogi Ricebowl", 27000)
        case _: 
            print("❌ Pilihan tidak valid!!! ❌")
            return None
        
def menu_dessert():
    print("\n 🍰 MENU DESSERT 🍰")
    print("1. Choco Lava Cake 🍫- Rp16.000")
    print("2. Strawberry Cheesecake 🍓- Rp18.000")
    print("3. Sweet Trilogia 🍨- Rp12.000")
    print("4. Banana Caramel Waffle 🍌- Rp14.000")
    pilih = input("Pilih menu dessert (1-4): ")
    match pilih: 
        case "1": return ("Choco Lava Cake", 16000)
        case "2": return ("Strawberry Cheesecake", 18000)
        case "3": return ("Sweet Trilogia", 12000)
        case "4": return ("Banana Caramel Waffle", 14000)
        case _: 
            print("❌ Pilihan tidak valid!!! ❌")
            return None

def menu_coffe_drink():
    print("\n ☕ MENU COFFE DRINK ☕")
    print("1. Mocha Serenity 🌸- Rp15.000")
    print("2. Boba Brew Coffe 🧋- Rp12.000")
    print("3. Caramel Cloud ☁️- Rp14.000")
    print("4. Midnight Brew 🌙- Rp16.000")
    pilih = input("Pilih menu coffe drink (1-4): ")
    match pilih: 
        case "1": return ("Mocha Serenity", 15000)
        case "2": return ("Boba Brew", 12000)
        case "3": return ("Caramel Cloud", 14000)
        case "4": return ("Midnight Brew", 16000)
        case _: 
            print("❌ Pilihan tidak valid!!! ❌")
            return None
        
def menu_noncoffe_drink():
    print("\n 🥤 Non-Coffee Drink 🥤")
    print("1. Choco Lush 🍫- Rp14.000")
    print("2. Matcha Bliss 🍃- Rp16.000")
    print("3. Cookies & Cream Dream 🍪- Rp15.000")
    print("4. Milo Rawrr 🦖- Rp12.000")
    pilih = input("Pilih non-coffe drink (1-4): ")
    match pilih: 
        case "1": return ("Choco Lush", 14000)
        case "2": return ("Matcha Bliss", 16000)
        case "3": return ("Cookies & Cream Dream", 15000)
        case "4": return ("Milo Rawrr", 12000)
        case _: 
            print("❌ Pilihan tidak valid!!! ❌")
            return None

# Memulai Program Utama                                                      

tampilan_menu_utama()
pilihan = input("Masukkan pilihan (1-4): ")

if pilihan == "1":
    item = menu_ricebowl()
elif pilihan == "2":
    item = menu_dessert()
elif pilihan == "3":
    item = menu_coffe_drink()
elif pilihan == "4":
    item = menu_noncoffe_drink()
else:
    print("❌ Pilihan tidak valid. Coba lagi!")
     
# Melakukan pembayaran
print("\n")
print("═"*90)
print(f"Pesanan anda adalah {item[0]} dengan harga Rp: {item[1]}")
print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
diskon = 0.2
potongan = item[1] * diskon
harga_akhir = item[1] - potongan
print(f"Silahkan melakukan pembayaran dengan harga setelah diskon, Rp : {harga_akhir}")
print("═"*90)

# Metode Pembayaran 
print("\n")
print("━"*90)
print("\n Silahkan melakukan pembayaran dengan beberapa metode pembayaran berikut: ")
print("1. Pembayaran Tunai💸")
print("2. Gesek Kartu ATM💳")
print("3. Scan QRIS📱")
print("4. Transfer Bank🏧")
print("┄"*90)
# Proses Pembayaran
metode = input("Pilih metode pembayaran (1-4): ")
match metode:
    case "1":
        print("\n💸 Anda memilih pembayaran tunai 💸")
        bayar = int(input(f"Serahkan uang tunai senilai Rp= {harga_akhir} kepada kasir kami🤗:"))
        konfirmasi = input("Apakah pembayaran sudah berhasil? (y/n): ")
        if konfirmasi == "y":
            if bayar == harga_akhir:
                kembalian = "-"
                print(f"""✅ Pembayaran tunai berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
                print("━"*90)
                print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
                print("                                        CAFE DO'SHEN              ")
                print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
                print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
                print(f" {item[0]}                      : Rp {item[1]} ")
                print(f"                                                           TOTAL : {harga_akhir}     ")
                print(f"                                                         KEMBALI : {kembalian}   ")
                print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
            elif bayar < harga_akhir:
                print(f"⚠️ Uang tunai anda kurang, mohon untuk membayar senilai Rp: {harga_akhir}")
                bayar = input(f"Serahkan uang tunai senilai Rp= {harga_akhir} kepada kasir kami🤗:")
                konfirmasi = input("Apakah pembayaran sudah berhasil? (y/n): ")
                if konfirmasi == "y":
                    if bayar == harga_akhir:
                        kembalian = "-"
                        print(f"""✅ Pembayaran tunai berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
                        print("━"*90)
                        print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
                        print("                                        CAFE DO'SHEN              ")
                        print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
                        print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
                        print(f" {item[0]}                      : Rp {item[1]} ")
                        print(f"                                                           TOTAL : {harga_akhir}     ")
                        print(f"                                                         KEMBALI : {kembalian}   ")
                        print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
                    else:
                        print(f"Mohon untuk membayar senilai Rp: {harga_akhir}")
                else:
                    print("⚠️ Silakan lakukan pembayaran di kasir sebelum meninggalkan tempat.")
            else:
                kembalian = bayar - harga_akhir
                print(f"Uang tunai anda senilai Rp: {bayar} ")
                print(f"Uang Kembalian Anda Rp: {kembalian}")
                print(f"""✅ Pembayaran tunai berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
                print("━"*90)
                print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
                print("                                        CAFE DO'SHEN              ")
                print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
                print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
                print(f" {item[0]}                      : Rp {item[1]} ")
                print(f"                                                           TOTAL : {harga_akhir}     ")
                print(f"                                                         KEMBALI : {kembalian}   ")
                print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
        else:
            print("⚠️ Silakan lakukan pembayaran di kasir sebelum meninggalkan tempat.")
    case "2":
        print("\n💳 Anda memilih Gesek Kartu ATM 💳")
        print("💡 Silakan gesekkan kartu dan dan masukkan PIN anda")
        bayar = input(f"Masukkan nominal senilai Rp= {harga_akhir}:")
        kembalian = "-"
        konfirmasi = input("Apakah pembayaran sudah berhasil? (y/n): ")
        if konfirmasi == "y":
            print(f"""✅ Pembayaran gesek kartu ATM berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
            print("━"*90)
            print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
            print("                                        CAFE DO'SHEN              ")
            print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
            print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
            print(f" {item[0]}                      : Rp {item[1]} ")
            print(f"                                                           TOTAL : {harga_akhir}     ")
            print(f"                                                         KEMBALI : {kembalian}   ")
            print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
        else:
            print("⚠️ Silakan lakukan pembayaran di kasir sebelum meninggalkan tempat.")
    case "3":
        print("\n📱 Anda memilih Scan QRIS 📱")
        print("🔍 Silakan scan QR Code di meja kasir")
        print("""Cafe Do'Shen
🔳🔲🔳🔲🔳🔲 
🔲🔳🔲🔳🔲🔳                    
🔳🔲🔳🔲🔳🔲
🔲🔳🔲🔳🔲🔳                   
🔳🔲🔳🔲🔳🔲""")
        bayar = input(f"Masukkan nominal senilai Rp= {harga_akhir}:")
        kembalian = "-"
        konfirmasi = input("Apakah pembayaran sudah berhasil? (y/n): ")
        if konfirmasi == "y":
            print(f"""✅ Pembayaran QRIS berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
            print("━"*90)
            print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
            print("                                        CAFE DO'SHEN              ")
            print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
            print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
            print(f" {item[0]}                      : Rp {item[1]} ")
            print(f"                                                           TOTAL : {harga_akhir}     ")
            print(f"                                                         KEMBALI : {kembalian}   ")
            print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
        else:
            print("⚠️ Silakan lakukan pembayaran di kasir sebelum meninggalkan tempat.")
    case "4":
        print("\n🏧 Anda memilih Transfer Bank 🏧")
        print("🏦 Nomor rekening: 202-552-0031 a.n. Cafe Do'Shen")
        no_rekening_cafe = 2025520031
        no_rekening_tujuan = int(input("Masukkan no rekening tujuan: "))
        bayar = input(f"Masukkan nominal senilai Rp= {harga_akhir}:")
        kembalian = "-"
        konfirmasi = input("Apakah pembayaran sudah berhasil? (y/n): ")
        if konfirmasi == "y":
            print(f"""✅ Pembayaran transfer bank berhasil!! Terima kasih dan 
selamat menikmati pesanan {item[0]} anda🙏""")
            print("━"*90)
            print("                             🧾   !!!STRUK PESANAN ANDA!!!   🧾      ")
            print("                                        CAFE DO'SHEN              ")
            print("""                          🎉🎉🎉 Hari pertama buka!!!!🎉🎉🎉
                      Nikmati diskon spesial 20% untuk semua menu
                            hanya berlaku hari ini aja!""")
            print(" ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ ")
            print(f" {item[0]}                      : Rp {item[1]} ")
            print(f"                                                           TOTAL : {harga_akhir}     ")
            print(f"                                                         KEMBALI : {kembalian}   ")
            print("                           💡Apapun masalahmu NGAFE solusinya 💡               ")
        else:
            print("⚠️ Silakan lakukan pembayaran di kasir sebelum meninggalkan tempat.")
print("━"*90)