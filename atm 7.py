PIN = "0055"
saldo = 1000000
    
def cek_saldo():
    print (f"SALDO ANDA : RP {saldo:,}")
           
def tarik_tunai():
    global saldo
    print("Silakan Masukkan jumlah Yang Ingin Di Tarik")
    tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
    if tarik > saldo:
     print("❌ Saldo tidak mencukupi!")
    elif tarik <= 0:
     print("Nominal tidak valid!!")
    else:
     saldo -= tarik
     print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo:,}")
     print("==========================")
     print("🏧  TRANSAKSI SELESAI  🏧")
     print("==========================")

def setor_tunai():
  global saldo
  setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp"))
  if setor <= 0:
   print("Setoran Tidak Valid!!")
  else:
    saldo += setor
    print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo:,}")
    print("==========================")
    print("🏧  TRANSAKSI SELESAI  🏧")
    print("==========================")

def keluar():
  print("TERIMAKASIH TELAH MENGGUNAKAN ATM ABC")

def atm():
  print ("SELAMAT DATANG DI ATM ABC")
  pin = str(input("Masukkan PIN Anda: "))
  if pin != PIN:
    print("PIN Anda Salah!!")    
  else:
   
    print("PIN Anda Benar")
  while True:
    print("===MENU UTAMA ATM ABC===")
    print("1. Cek Saldo  ")
    print("2. Tarik Tunai")
    print("3. Setor Tunai")
    print("4. Keluar     ")
    pilihan= input("Pilih Menu (1-4): ")
    match pilihan:
      case "1":
          cek_saldo()
      case"2":
          tarik_tunai()
      case"3":
          setor_tunai()
      case"4":
          keluar()
          break
      case _:
          print("Pilihan Tidak Valid Silakan Coba Lagi!!")
          
atm()