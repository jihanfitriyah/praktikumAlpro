Pin = 123456
Saldo = 1000000
Rekening_Tujuan = 1928079
print("*"*25)
print("  SELAMAT DATANG DI ATM ")
print("*"*25)
PIN = int(input("MASUKKAN PIN ANDA:"))
if PIN == Pin:
    print("Selamat Datang Dimenu ATM")
    print("Silahkan Pilih Menu Yang Tersedia")
    print("1. Cek Saldo")
    print("2. Tarik Tunai")
    print("3. Setor Tunai")
    print("4. Transfer")
    Pilihan = input(f"\n Pilih Menu (1/2/3/4):")
    if Pilihan == "1":
        print(f"\n Saldo Anda Saat Ini Adalah: Rp{Saldo:,}")
        kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
        if kembali == "yes":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            print("4️⃣  Transfer")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
            elif pilihan2 == "2":
                tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                if tarik > Saldo:
                    print("❌ Saldo tidak mencukupi!")
                elif tarik <= 0:
                    print("⚠ Jumlah penarikan tidak valid!")
                else:
                    Saldo -= tarik
                    print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            elif pilihan2 == "3":
                setor = int(input("💸 Masukkan Uang Anda: Rp "))
                if setor <= 0:
                    print("⚠ Jumlah setoran tidak valid!")
                else:
                    Saldo += setor
                print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                print("\n===================================")
                print("🏧  TRANSAKSI SELESAI  🏧")
                print("===================================")
            elif pilihan2 == "4":
                Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                if Jumlah_Transfer <= Saldo:
                    Saldo -= Jumlah_Transfer 
                    print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                    print(f"Saldo Anda Sekarang: Rp{Saldo}")
                else:
                    print("\n Silakan Ambil uang Anda")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    elif Pilihan == "2":
        tarik = int (input("Masukkan Jumlah Yang Ingin Di Tarik: Rp"))
        if  tarik <= Saldo:
            Saldo -= tarik 
            print(f"\n Penarikan Anda Berhasil Sisa Saldo Anda: Rp {Saldo:,}")
            kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
            if kembali == "yes":
                print("\n✨ Kembali ke menu utama...")
                print("1️⃣  Cek Saldo")
                print("2️⃣  Tarik Tunai")
                print("3️⃣  Setor Tunai")
                print("4️⃣  Transfer")
                pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
                if pilihan2 == "1":
                    print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
                elif pilihan2 == "2":
                    tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                    if tarik > Saldo:
                        print("❌ Saldo tidak mencukupi!")
                    elif tarik <= 0:
                        print("⚠ Jumlah penarikan tidak valid!")
                    else:
                        Saldo -= tarik
                        print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "3":
                    setor = int(input("💸 Masukkan Uang Anda: Rp "))
                    if setor <= 0:
                        print("⚠ Jumlah setoran tidak valid!")
                    else:
                        Saldo += setor
                        print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "4":
                    Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                    Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                    if Jumlah_Transfer <= Saldo:
                        Saldo -= Jumlah_Transfer 
                        print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                        print(f"Saldo Anda Sekarang: Rp{Saldo}")
                    else:
                        print("\n Silakan Ambil uang Anda")
                        print("❌ Pilihan tidak valid!")
                else:
                    print("\n Saldo Tidak Mencukupi!")
            else:
                print("\n===================================")
                print("💳 Terima kasih, sampai jumpa! 🙏")
                print("===================================")
        else:
            print("\n Saldo Tidak Mencukupi!")
    elif Pilihan == "3":
        Nominal = int (input("Masukkan Uang Anda: Rp"))
        if Nominal <= Saldo:
            Saldo += Nominal 
            print(f"\n Setoran berhasil Saldo Anda Sekarang: Rp {Saldo:,}")
            kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
            if kembali == "yes":
                print("\n✨ Kembali ke menu utama...")
                print("1️⃣  Cek Saldo")
                print("2️⃣  Tarik Tunai")
                print("3️⃣  Setor Tunai")
                print("4️⃣  Transfer")
                pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
                if pilihan2 == "1":
                        print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
                elif pilihan2 == "2":
                    tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                    if tarik > Saldo:
                        print("❌ Saldo tidak mencukupi!")
                    elif tarik <= 0:
                        print("⚠ Jumlah penarikan tidak valid!")
                    else:
                        Saldo -= tarik
                        print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "3":
                    setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                    if setor <= 0:
                        print("⚠ Jumlah setoran tidak valid!")
                    else:
                        Saldo += setor
                        print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "4":
                    Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                    Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                    if Jumlah_Transfer <= Saldo:
                        Saldo -= Jumlah_Transfer 
                        print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                        print(f"Saldo Anda Sekarang: Rp{Saldo}")
                    else:
                        print("\n Silakan Ambil uang Anda")
                else:
                    print("❌ Pilihan tidak valid!")
            else:
                print("\n===================================")
                print("💳 Terima kasih, sampai jumpa! 🙏")
                print("===================================")
        else:
            print("\n Saldo Tidak Mencukupi!")
            kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
            if kembali == "yes":
                print("\n✨ Kembali ke menu utama...")
                print("1️⃣  Cek Saldo")
                print("2️⃣  Tarik Tunai")
                print("3️⃣  Setor Tunai")
                print("4️⃣  Transfer")
                pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
                if pilihan2 == "1":
                        print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
                elif pilihan2 == "2":
                        tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                        if tarik > Saldo:
                            print("❌ Saldo tidak mencukupi!")
                        elif tarik <= 0:
                            print("⚠ Jumlah penarikan tidak valid!")
                        else:
                            Saldo -= tarik
                            print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                            print("\n===================================")
                            print("🏧  TRANSAKSI SELESAI  🏧")
                            print("===================================")
                elif pilihan2 == "3":
                        setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                        if setor <= 0:
                            print("⚠ Jumlah setoran tidak valid!")
                        else:
                            Saldo += setor
                            print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                            print("\n===================================")
                            print("🏧  TRANSAKSI SELESAI  🏧")
                            print("===================================")
                elif pilihan2 == "4":
                    Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                    Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                    if Jumlah_Transfer <= Saldo:
                        Saldo -= Jumlah_Transfer 
                        print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                        print(f"Saldo Anda Sekarang: Rp{Saldo}")
                    else:
                        print("\n Silakan Ambil uang Anda")
                else:
                    print("❌ Pilihan tidak valid!")
            else:
                print("\n===================================")
                print("💳 Terima kasih, sampai jumpa! 🙏")
                print("===================================")
    elif Pilihan == "4":
        Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
        Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
        if Jumlah_Transfer <= Saldo:
            Saldo -= Jumlah_Transfer 
            print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
            print(f"Saldo Anda Sekarang: Rp{Saldo}")
            kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
            if kembali == "yes":
                print("\n✨ Kembali ke menu utama...")
                print("1️⃣  Cek Saldo")
                print("2️⃣  Tarik Tunai")
                print("3️⃣  Setor Tunai")
                print("4️⃣  Transfer")
                pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
                if pilihan2 == "1":
                        print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
                elif pilihan2 == "2":
                    tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                    if tarik > Saldo:
                        print("❌ Saldo tidak mencukupi!")
                    elif tarik <= 0:
                        print("⚠ Jumlah penarikan tidak valid!")
                    else:
                        Saldo -= tarik
                        print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "3":
                    setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                    if setor <= 0:
                        print("⚠ Jumlah setoran tidak valid!")
                    else:
                        Saldo += setor
                        print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "4":
                    Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                    Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                    if Jumlah_Transfer <= Saldo:
                        Saldo -= Jumlah_Transfer 
                        print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                        print(f"Saldo Anda Sekarang: Rp{Saldo}")
                    else:
                        print("\n Silakan Ambil uang Anda")
                else:
                    print("❌ Pilihan tidak valid!")
            else:
                print("\n===================================")
                print("💳 Terima kasih, sampai jumpa! 🙏")
                print("===================================")
        else:
            print("\n Silakan Ambil uang Anda")
            kembali = input("\n Kembali Ke Menu Utama? (yes/no)")
            if kembali == "yes":
                print("\n✨ Kembali ke menu utama...")
                print("1️⃣  Cek Saldo")
                print("2️⃣  Tarik Tunai")
                print("3️⃣  Setor Tunai")
                print("4️⃣  Transfer")
                pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3/4): ")
                if pilihan2 == "1":
                        print(f"💰 Saldo Anda saat ini adalah: Rp {Saldo}")
                elif pilihan2 == "2":
                    tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                    if tarik > Saldo:
                        print("❌ Saldo tidak mencukupi!")
                    elif tarik <= 0:
                        print("⚠ Jumlah penarikan tidak valid!")
                    else:
                        Saldo -= tarik
                        print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "3":
                    setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                    if setor <= 0:
                        print("⚠ Jumlah setoran tidak valid!")
                    else:
                        Saldo += setor
                        print(f"✅ Setoran berhasil! Saldo sekarang: Rp {Saldo}")
                        print("\n===================================")
                        print("🏧  TRANSAKSI SELESAI  🏧")
                        print("===================================")
                elif pilihan2 == "4":
                    Rekening_Tujuan = input("Masukkan Nomor Rekening Yang Akan Dituju:")
                    Jumlah_Transfer = int(input("Masukkan Jumlah Yang Akan Di Transfer: Rp"))
                    if Jumlah_Transfer <= Saldo:
                        Saldo -= Jumlah_Transfer 
                        print (f"Transfer Rp{Jumlah_Transfer} Ke Rekening {Rekening_Tujuan} berhasil")
                        print(f"Saldo Anda Sekarang: Rp{Saldo}")
                    else:
                        print("\n Silakan Ambil uang Anda")
                else:
                    print("❌ Pilihan tidak valid!")
            else:
                print("\n===================================")
                print("💳 Terima kasih, sampai jumpa! 🙏")
                print("===================================")
    else:
        print("❌ Pilihan tidak valid!")
else:
    print("PIN Anda Salah, Silahkan Ambil Kartu Anda")