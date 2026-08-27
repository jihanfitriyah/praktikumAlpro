saldo = 1000000  # Saldo awal Rp 1.000.000
PIN = 171006

print("=====================================")
print("       🏧 SELAMAT DATANG DI ATM 🏧     ")
print("=====================================")

pin = int(input("🔐 Masukkan PIN anda: "))

if pin == PIN :
    print("=====================================")
    print("1️⃣  Cek Saldo")
    print("2️⃣  Tarik Tunai")
    print("3️⃣  Setor Tunai")
    print("=====================================")
    pilihan = input("👉 Masukkan pilihan Anda (1/2/3): ")
    print("-------------------------------------")
    if pilihan == "1":
        print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                if tarik > saldo:
                    print("❌ Saldo tidak mencukupi!")
                elif tarik <= 0:
                    print("⚠️ Jumlah penarikan tidak valid!")
                else:
                    saldo -= tarik
                    print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            elif pilihan2 == "3":
                setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                if setor <= 0:
                    print("⚠️ Jumlah setoran tidak valid!")
                else:
                    saldo += setor
                    print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    elif pilihan == "2":
        tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
        if tarik > saldo:
            print("❌ Maaf, saldo Anda tidak mencukupi!")
        elif tarik <= 0:
            print("⚠️ Jumlah penarikan tidak valid!")
        else:
            saldo -= tarik
            print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
            print("\n===================================")
            print("🏧  TRANSAKSI SELESAI  🏧")
            print("===================================")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                print("⚠️ Anda baru saja menarik uang!")
            elif pilihan2 == "3":
                setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                if setor <= 0:
                    print("⚠️ Jumlah setoran tidak valid!")
                else:
                    saldo += setor
                    print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    elif pilihan == "3":
        setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
        if setor <= 0:
            print("⚠️ Jumlah setoran tidak valid!")
        else:
            saldo += setor
            print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
            print("\n===================================")
            print("🏧  TRANSAKSI SELESAI  🏧")
            print("===================================")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                if tarik > saldo:
                    print("❌ Saldo tidak mencukupi!")
                elif tarik <= 0:
                    print("⚠️ Jumlah penarikan tidak valid!")
                else:
                    saldo -= tarik
                    print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            elif pilihan2 == "3":
                print("⚠️ Anda baru saja setor uang!")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    else:
        print("❌ Pilihan tidak valid! coba lagi dan masukkan pilihan yang benar 1/2/3")
else:
    print("❌ PIN yang anda masukkan salah! coba lagi dan pastikan PIN anda sudah benar\n")
    print("=====================================")
    pin = int(input("🔐 Masukkan kembali PIN anda: "))
if pin == PIN :
    print("=====================================")
    print("1️⃣  Cek Saldo")
    print("2️⃣  Tarik Tunai")
    print("3️⃣  Setor Tunai")
    print("=====================================")
    pilihan = input("👉 Masukkan pilihan Anda (1/2/3): ")
    print("-------------------------------------")
    if pilihan == "1":
        print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                if tarik > saldo:
                    print("❌ Saldo tidak mencukupi!")
                elif tarik <= 0:
                    print("⚠️ Jumlah penarikan tidak valid!")
                else:
                    saldo -= tarik
                    print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            elif pilihan2 == "3":
                setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                if setor <= 0:
                    print("⚠️ Jumlah setoran tidak valid!")
                else:
                    saldo += setor
                    print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    elif pilihan == "2":
        tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
        if tarik > saldo:
            print("❌ Maaf, saldo Anda tidak mencukupi!")
        elif tarik <= 0:
            print("⚠️ Jumlah penarikan tidak valid!")
        else:
            saldo -= tarik
            print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
            print("\n===================================")
            print("🏧  TRANSAKSI SELESAI  🏧")
            print("===================================")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                print("⚠️ Anda baru saja menarik uang!")
            elif pilihan2 == "3":
                setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
                if setor <= 0:
                    print("⚠️ Jumlah setoran tidak valid!")
                else:
                    saldo += setor
                    print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    elif pilihan == "3":
        setor = int(input("💸 Masukkan jumlah uang yang ingin disetor: Rp "))
        if setor <= 0:
            print("⚠️ Jumlah setoran tidak valid!")
        else:
            saldo += setor
            print(f"✅ Setoran berhasil! Saldo sekarang: Rp {saldo}")
            print("\n===================================")
            print("🏧  TRANSAKSI SELESAI  🏧")
            print("===================================")
        kembali = input("\n🔁 Kembali ke menu utama? (y/n): ")
        if kembali == "y":
            print("\n✨ Kembali ke menu utama...")
            print("1️⃣  Cek Saldo")
            print("2️⃣  Tarik Tunai")
            print("3️⃣  Setor Tunai")
            pilihan2 = input("👉 Masukkan pilihan Anda (1/2/3): ")
            if pilihan2 == "1":
                print(f"💰 Saldo Anda saat ini adalah: Rp {saldo}")
            elif pilihan2 == "2":
                tarik = int(input("🏧 Masukkan jumlah uang yang ingin ditarik: Rp "))
                if tarik > saldo:
                    print("❌ Saldo tidak mencukupi!")
                elif tarik <= 0:
                    print("⚠️ Jumlah penarikan tidak valid!")
                else:
                    saldo -= tarik
                    print(f"✅ Penarikan berhasil! Saldo tersisa: Rp {saldo}")
                    print("\n===================================")
                    print("🏧  TRANSAKSI SELESAI  🏧")
                    print("===================================")
            elif pilihan2 == "3":
                print("⚠️ Anda baru saja setor uang!")
            else:
                print("❌ Pilihan tidak valid!")
        else:
            print("\n===================================")
            print("💳 Terima kasih, sampai jumpa! 🙏")
            print("===================================")
    else:
        print("❌ Pilihan tidak valid! coba lagi dan masukkan pilihan yang benar 1/2/3")
else:
    print("❌ PIN yang anda masukkan salah! coba lagi dan pastikan PIN anda sudah benar\n")
    print("=====================================")
