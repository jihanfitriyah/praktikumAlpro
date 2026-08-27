def menu_utama():
    print("  Selamat Datang di Toko Baju Wanita Soey")
    print("         💎💠Soey for Diamonds💎💠")
    print("↘↘Silahkan Pilih Menu utama di Toko Kami↙↙ ")
    print("1. Atasan wanita👚")
    print("2. Bawahan wanita👖")

def atasan_perempuan():
    print("+"*45)
    print("             👚 Atasan Wanita 👚")
    print("+"*45)
    print ("1. Kaus")
    print ("2. Kemeja")
    print ("3. Tunik")
    
    submenu = input("Pilih Atasan Wanita (1-3): ").lower()
    match submenu:
        case "1":
            print ("Silahkan pilih warna kaus: ")
            print("1. Putih")
            print("2. Hitam")
            warnakaus = input("Masukkan pilihan warna kaus(1-2): ").lower()
            match warnakaus:
                case "1":
                    print ("Silahkan pilih ukuran kaus putih: ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurankaus = input("Masukkan ukuran kaus putih(1-3): ").lower()
                    match ukurankaus:
                        case "1":
                            return("kaus putih uk.XL", 100000)
                        case "2":
                            return("kaus putih uk.L", 100000)
                        case "3":
                            return("kaus putih uk.M", 100000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case "2":
                    print ("Silahkan pilih ukuran kaus hitam : ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurankaus = input("Masukkan ukuran kaus hitam(1-3): ").lower()
                    match ukurankaus:
                        case "1":
                            return("kaus hitam uk.XL", 100000)
                        case "2":
                            return("kaus hitam uk.L", 100000)
                        case "3":
                            return("kaus hitam uk.M", 100000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case _:
                    print("pilihan tidak valid!!!")
        case "2":
            print ("Silahkan pilih warna kemeja: ")
            print("1. Putih")
            print("2. Hitam")
            warnakemeja = input("Masukkan pilihan warna kemeja(1-2): ").lower()
            match warnakemeja:
                case "1":
                    print ("Silahkan pilih ukuran kemeja putih: ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurankemeja = input("Masukkan ukuran kemeja putih(1-3): ").lower()
                    match ukurankemeja:
                        case "1":
                            return("kemeja putih uk.XL", 150000)
                        case "2":
                            return("kemeja putih uk.L", 150000)
                        case "3":
                            return("kemeja putih uk.M", 150000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case "2":
                    print ("Silahkan pilih ukuran kemeja hitam : ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurankemeja = input("Masukkan ukuran kemeja hitam(1-3): ").lower()
                    match ukurankemeja:
                        case "1":
                            return("kemeja hitam uk.XL", 150000)
                        case "2":
                            return("kemeja hitam uk.L", 150000)
                        case "3":
                            return("kemeja hitam uk.M", 150000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case _:
                    print("pilihan tidak valid!!")
        case "3":
            print ("Silahkan pilih warna Tunik: ")
            print("1. Putih")
            print("2. Hitam")
            warnatunik = input("Masukkan pilihan warna Tunik(1-2): ").lower()
            match warnatunik:
                case "1":
                    print ("Silahkan pilih ukuran Tunik putih: ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurantunik = input("Masukkan ukuran Tunik putih(1-3): ").lower()
                    match ukurantunik:
                        case "1":
                            return("Tunik putih uk.XL", 500000)
                        case "2":
                            return("Tunik putih uk.L", 500000)
                        case "3":
                            return("Tunik putih uk.M", 500000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case "2":
                    print ("Silahkan pilih ukuran Tunik hitam : ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurantunik = input("Masukkan ukuran Tunik hitam(1-3): ").lower()
                    match ukurantunik:
                        case "1":
                            return("Tunik hitam uk.XL", 600000)
                        case "2":
                            return("Tunik hitam uk.L", 600000)
                        case "3":
                            return("Tunik hitam uk.M", 600000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case _:
                    ("pilihan tidak valid!!!")
        case _:
            print("pilihan tidak valid!!")

def bawahan_perempuan():
    print("+"*45)
    print("            👖Bawahan Wanita👖")
    print("+"*45)
    print("1. Celana")
    print("2. Rok")
    
    submenu = input("Pilih Bawahan Wanita (1-2): ").lower()
    match submenu:
        case "1":
            print ("Silahkan pilih warna celana: ")
            print("1. Putih")
            print("2. Hitam")
            warnacelana = input("Masukkan pilihan warna celana(1-2): ").lower()
            match warnacelana:
                case "1":
                    print ("Silahkan pilih ukuran celana putih: ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurancelana = input("Masukkan ukuran celana putih(1-3): ").lower()
                    match ukurancelana:
                        case "1":
                            return("celana putih uk.XL", 150000)
                        case "2":
                            return("celana putih uk.L", 150000)
                        case "3":
                            return("celana putih uk.M", 150000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case "2":
                    print ("Silahkan pilih ukuran celana hitam : ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukurancelana = input("Masukkan ukuran celana hitam(1-3): ").lower()
                    match ukurancelana:
                        case "1":
                            return("celana hitam uk.XL", 150000)
                        case "2":
                            return("celana hitam uk.L", 150000)
                        case "3":
                            return("celana hitam uk.M", 150000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case _:
                    print("pilihan tidak valid!!!")
        case "2":
            print ("Silahkan pilih warna Rok: ")
            print("1. Putih")
            print("2. Hitam")
            warnarok = input("Masukkan pilihan warna Rok(1-3): ").lower()
            match warnarok:
                case "1":
                    print ("Silahkan pilih ukuran Rok putih: ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukuranrok = input("Masukkan ukuran Rok putih(1-3): ").lower()
                    match ukuranrok:
                        case "1":
                            return("Rok putih uk.XL", 200000)
                        case "2":
                            return("Rok putih uk.L", 200000)
                        case "3":
                            return("Rok putih uk.M", 200000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case "2":
                    print ("Silahkan pilih ukuran Rok hitam : ")
                    print("1. XL")
                    print("2. L")
                    print("3. M")
                    ukuranrok = input("Masukkan ukuran Rok hitam(1-3): ").lower()
                    match ukuranrok:
                        case "1":
                            return("Rok hitam uk.XL", 200000)
                        case "2":
                            return("Rok hitam uk.L", 200000)
                        case "3":
                            return("Rok hitam uk.M", 200000)
                        case _:
                            print ("pilihan tidak valid!!")
                            return None
                case _:
                    ("pilihan tidak valid!!!")
        case _:
            print("pilihan tidak valid!!")

menu_utama()
pilihan = input("Masukkan Pilihan Anda(1-2): ").lower()
if pilihan =="1":
    barang = atasan_perempuan()
elif pilihan =="2":
    barang = bawahan_perempuan()
else:
    print("Pilihan Tidak Valid,Silahkan Pilih Menu Yang Sesuai!!")



                                                                    #pembayaran
                                                                    
print("\n")
print("-"*145)
print(f"Pesanan Anda Adalah {barang[0]} Dengan Total harga RP {barang[1]:,}")
print("Silahkan Lakukan Pembayaran💵 ")
print("Pilih Metode Pembayaran Anda")
print("1. cash💸")
print("2. Transfer bank 📲")
print("🔖 Promo untuk Hari Ini Diskon 5% Untuk Pembelian diatas 500.000 !!! 🔖")

diskon = 5/100
tdiskon= barang [1]*diskon
hargafinal = barang [1] - tdiskon
harga = barang[1]


metode = input("Pilih Metode Pembayaran Anda(1-2): ")
print("~"*145)
match metode:
    case "1":
        print ("Anda Memilih Pembayaran Menggunakan Cash💸")
        if barang[1] >= 500000:
            print("🔖 Anda Mendapatkan Diskon 5% 🔖")
            print(f"Total Belanja Anda Adalah Rp.{hargafinal:,}")
            bayar= int(input(f"Berikan Uang Anda untuk Pembayaran Sebesar Rp.{hargafinal:,}: "))
            confirm = input("Apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
            if confirm=="y":
                if bayar == hargafinal:
                    kembalian = "-"
                    print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                    print("~"*145)
                    print("            🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻 ")
                    print("      Jika Ada Ketidaknyamanan Kami Mohon Maaf,"    
                    " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                    print("~"*145)
                elif bayar < hargafinal:
                    print("Mohon Maaf Uang Anda Kurang")
                    print(f"Total Belanja Anda Adalah Rp.{hargafinal:,}")
                    bayar= int(input(f"Berikan Uang Anda untuk Pembayaran Sebesar Rp.{hargafinal:,}: "))
                    confirm = input("Apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
                    if confirm=="y":
                        if bayar == hargafinal:
                            kembalian = "-"
                            print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                            print("~"*145)
                            print("            🙏🏻Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                            print ("   Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                            print("~"*145)
                        elif bayar > hargafinal:
                            kembalian =  bayar - hargafinal 
                            print(f"Pembayaran Anda Sebesar Rp {bayar:,}")
                            print(f"Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                            print("~"*145)
                            print("             🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                            print ("   Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")   
                            print("~"*145)
                        else:
                            print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
                    else:
                        print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
                else:
                    kembalian =  bayar - hargafinal 
                    print(f"Pembayaran Anda Sebesar Rp {bayar:,}")
                    print(f"Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                    print("~"*145)
                    print("                     🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                    print ("           Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                    " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧") 
                    print("~"*145)   
            else:
                print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
        else:
            print(f"Total Belanja Anda Adalah Rp.{harga:,}")
            bayar= int(input(f"Berikan Uang Anda untuk Pembayaran Sebesar Rp.{harga:,}: "))
            confirm = input("apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
            if confirm=="y":
                if bayar == harga:
                    kembalian = "-"
                    print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                    print("~"*145)
                    print("                    🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                    print ("          Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                    " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                    print("~"*145)
                elif bayar < harga:
                    print("Mohon Maaf Uang Anda Kurang")
                    print(f"Total Belanja Anda Adalah Rp.{harga:,}")
                    bayar= int(input(f"Berikan Uang Anda untuk Pembayaran Sebesar Rp.{harga:,}: "))
                    confirm = input("Apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
                    if confirm=="y":
                        if bayar == harga:
                            kembalian = "-"
                            print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                            print("~"*145)
                            print("            🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                            print ("   Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            "Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                            print("~"*145)
                        elif bayar > harga:
                            kembalian =  bayar - harga 
                            print(f"Pembayaran Anda Sebesar Rp {bayar:,}")
                            print(f"Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                            print("~"*145)
                            print("            🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                            print("   Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")   
                            print("~"*145)
                        else:
                            print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
                    else:
                        print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
                else:
                    kembalian =  bayar - harga 
                    print(f"Pembayaran Anda Sebesar Rp {bayar:,}")
                    print(f"Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                    print("~"*145)
                    print("            🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                    print ("       Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                    "Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")    
                    print("~"*145)

            else:
                print("⚠ Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!! ⚠")
    case "2":
        print("Anda Memilih Pembayaran Meeggunakan Transfer Bank📲")
        if barang[1]>=500000:
            print("🔖 Anda Mendapatkan Diskon 5% 🔖")
            print(f"Total Belanja Anda Adalah Rp.{hargafinal:,}")
            print("Nomor Rekening Soey: 2025520055")
            norektoko = int(input("Masukkan Nomor Rekening: ")) 
            bayar = int(input(f"Masukkan Nominal Pembayaran Sebesar Rp.{hargafinal:,}: "))
            kembali = "-"
            confirm = input("Silahkan Tunjukkan Pada Kasir, Apakah Anda Sudah melakukan Pembayaran? (y/n): ").lower()
            if confirm == "y":
                print("_."*73)
                print("                                                           `STRUK PEMBELIAN`")
                print("                                                               SOEY STORE  ")
                print("                                                     💎💠 SOEY FOR DIAMONDS💎💠 ")
                print("_."*73)
                print(f"{barang[0]}                        : {barang[1]:,}")
                print(f"                                   Disscount🔖 : -{tdiskon:,}")
                print(f"                                   Total        : {hargafinal:,}")
                print(f"                                   Kembalian    : {kembali}")
                print("#"*130)
                print("                 🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                print ("      Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                " Dan Silakan Lapor pada Layanan Penganduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                print("#"*130)
            else:
                print("⚠ Silahkan Melakukan pembayaran Sebelum Anda Meninggalkan Toko Kami ⚠")    
        else:
            print(f"Total Belanja Anda Adalah Rp.{harga:,}")   
            print("Nomor Rekening Soey: 2025520055")
            norektoko = int(input("Masukkan Nomor Rekening: ")) 
            bayar = int(input(f"Masukkan Nominal Pembayaran Sebesar Rp.{harga:,}: "))
            kembali = "-"
            confirm = input("Silahkan Tunjukkan Pada Kasir, Apakah Anda Sudah melakukan Pembayaran? (y/n): ").lower()
            if confirm == "y":
                print("_."*73)
                print("                                                          `STRUK PEMBELIAN`")
                print("                                                              SOEY STORE  ")
                print("                                                    💎💠 SOEY FOR DIAMONDS 💎💠")
                print("_."*73)
                print(f"{barang[0]}                            : {barang[1]}")
                print(f"                                   Total     : {harga:,}")
                print(f"                                   Kembalian : {kembali}")
                print("#"*130)
                print("                🙏🏻 Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami 🙏🏻")
                print ("     Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                " Dan Silakan Lapor pada Layanan Pengaduan Kami di Soey.lapor @gmail.com 🤳🏻📧")
                print("#"*130)
            else:
                print("⚠ Silahkan Melakukan pembayaran Sebelum Anda Meninggalkan Toko Kami ⚠")    
