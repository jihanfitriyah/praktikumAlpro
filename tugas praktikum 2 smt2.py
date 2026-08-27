#def hitung_luas_persegi_panjang():
 #   panjang = float(input("masukkan panjang persegi: "))
  #  lebar = float(input("masukkan lebar persegi: "))             
   # hitung = panjang * lebar
    #return hitung
#hasil = hitung_luas_persegi_panjang()
#print(f"Luas persegi panjang adalah : {hasil:,}".replace(",","."))

#def buat_akun(username="", peran="User"):
   # print("1. Username")
  #  print("2. Username + Kata sandi")
   # pilihan = int(input("anda akan login melalui apa?(1/2): "))
    #username = str(input("Silahkan Masukkan Username Anda: "))
    #if pilihan == 1 :
     #   print(f"Akun {username} Berhasil Dibuat Sebagai User")
    #else:
     #   peran = str(input("Silahkan Masukkan Sandi Anda: "))
      #  if peran =="Admin":
       #     print(f"Akun {username} Berhasil Dibuat Sebagai Admin")

#buat_akun()
#def buat_akun(username, peran="User"):
     #print(f"Akun {username} Berhasil Dibuat Sebagai {peran}")

#buat_akun("jihan", "Admin")
#buat_akun("salsa")

keranjang = [
    {"barang": "Buku", "harga": 20000, "jumlah": 2},
    {"barang": "Pena", "harga": 5000, "jumlah": 3},
    {"barang": "Tas", "harga": 150000, "jumlah": 1}
]
def tampilan (isi_keranjang):
    for item in isi_keranjang:
        print(f"Barang : {item['barang']}")
        print(f"Harga  : {item['harga']}")
        print(f"Jumlah : {item['jumlah']}")
        print("*"*25)

def hitung_total_belanja(isi_keranjang):
    total_semua=0
    for item in isi_keranjang:
        total=item["harga"]*item["jumlah"]
        total_semua += total
    return total_semua
tampilan(keranjang)
bayar = hitung_total_belanja(keranjang)
print (f"Total Belanja Yang Harus Dibayar Adalah RP. {bayar:,}".replace (",","."))