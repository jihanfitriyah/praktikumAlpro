# Python 3.10+
bulan = 12

match bulan:
    case 12 | 1 | 2:
        musim = "Musim Dingin"
    case 3 | 4 | 5:
        musim = "Musim Semi"
    case 6 | 7 | 8:
        musim = "Musim Panas"
    case 9 | 10 | 11:
        musim = "Musim Gugur"
    case _:
        musim = "Bulan tidak valid"

print(f"Bulan {bulan}: {musim}")


# Python 3.10+
command = "save"

match command.lower():
    case "save" | "s":
        print("💾 Menyimpan file...")
    case "load" | "l":
        print("📂 Memuat file...")
    case "quit" | "q" | "exit":
        print("👋 Keluar dari program...")
    case "help" | "h":
        print("❓ Menampilkan bantuan...")
    case _:
        print("❌ Perintah tidak dikenal")


# Python 3.10+
nilai = 85

match nilai:
    case n if n >= 90:
        grade = "A"
        keterangan = "Excellent"
    case n if 80 <= n < 90:
        grade = "B"
        keterangan = "Good"
    case n if 70 <= n < 80:
        grade = "C"
        keterangan = "Average"
    case n if 60 <= n < 70:
        grade = "D"
        keterangan = "Below Average"
    case n if n < 60:
        grade = "E"
        keterangan = "Poor"
    case _:
        grade = "Invalid"
        keterangan = "Nilai tidak valid"

print(f"Nilai: {nilai}, Grade: {grade}, {keterangan}")


print("\n")
print(f"Pesanan Anda Adalah{barang[0]} Dengan Total harga RP {barang[1]}")
print("Silahkan Lakukan Pembayaran ")
print("Pilih Metode Pembayaran Anda")
print("1. cash")
print("2. Transfer bank ")
print("Promo untuk Hari Ini Diskon 5% Untuk Pembelian diatas 500.000 !!!")

diskon = 5%100
tdiskon= barang [1]*diskon
hargafinal = barang [1] - tdiskon
harga = barang[1]

metode = input("Pilih Metode Pembayaran Anda(1-2): ")
match metode:
    case "1":
        print ("Anda Memilih Pembayaran Menggunakan Cash")
        if barang[1] >= 500000:
            print("Anda Mendapatkan Diskon 5% ")
            print("Total Belanja Anda Adalah Rp.{hargafinal:,}")
            bayar= int(input(f"Masukkan Jumlah Uang Anda untuk Pembayaran Seharga Rp.{hargafinal:,}"))
            confirm = input("apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
            if confirm=="y":
                if bayar == hargafinal:
                    kembalian = "-"
                    print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                    print("Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami ")
                    print ("Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                    "Dan Silakan Lapor pada Layanan Penganduan Kami di Soey.lapor @gmail.com")
                elif bayar < hargafinal:
                    print("Mohon Maaf Uang Anda Kurang")
                    print("Total Belanja Anda Adalah Rp.{hargafinal:,}")
                    bayar= int(input(f"Masukkan Jumlah Uang Anda untuk Pembayaran Seharga Rp.{hargafinal:,}"))
                    confirm = input("apakah Kasir Sudah Menerima Uang Anda(y/n)").lower()
                    if confirm=="y":
                        if bayar == hargafinal:
                            kembalian = "-"
                            print("Pembayaran Telah Selesai Dan Uang Anda Pas")
                            print("Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami ")
                            print ("Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            "Dan Silakan Lapor pada Layanan Penganduan Kami di Soey.lapor @gmail.com")
                        elif bayar > hargafinal:
                            kembalian =  bayar - hargafinal 
                            print("Pembayaran Anda Sebesar Rp {bayar:,}")
                            print("Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                            print("Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami ")
                            print ("Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                            "Dan Silakan Lapor pada Layanan Penganduan Kami di Soey.lapor @gmail.com")   
                        else:
                            print("Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!!")
                    else:
                        print("Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!!")
                else:
                    kembalian =  bayar - hargafinal 
                    print("Pembayaran Anda Sebesar Rp {bayar:,}")
                    print("Silahkan Ambil Kembalian Anda Sebesar Rp {kembalian:,}") 
                    print("Terimakasih Telah Berbelanja Di Toko Soey,Kepuasan Anda Adalah Nomor 1 Bagi Kami ")
                    print ("Jika Ada Ketidaknyamanan Kami Mohon Maaf," 
                    "Dan Silakan Lapor pada Layanan Penganduan Kami di Soey.lapor @gmail.com")    

            else:
                print("Silahkan Lakukan Pembayaran Di Kasir Sebelum Anda Pergi!!!")
        else:
            print("Total Belanja Anda Adalah Rp.{harga:,}")