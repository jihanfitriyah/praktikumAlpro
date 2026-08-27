def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke   = ke.lower()
    match (dari, ke):
        case(a,b) if a == b:
            return nilai
        case ("c", "f"):
            return (nilai*9/5) + 32
        case ("c", "k"):
            return (nilai+273)
        case ("f", "c"):
            return (nilai-32)* 5/9
        case ("f", "k"):
            return (nilai-32)*5/9+273
        case ("k", "c"):
            return (nilai-273)
        case ("k", "f"):
            return (nilai-273)*9/5+32
        case _:
            return"Pilihan Tidak Valid!"
print("🫧"*50)     
print("           🌡🌡🌡 PROGRAM KONVERSI SUHU🌡🌡🌡")
print("🫧"*50)
print("Skala yang tersedia: C(Celsius), F(Fahrenheit), K(Kelvin)")
nilai = float(input("Masukkan Nilai Suhu:"))
dari  = (input("Konversi dari (C/F/K):"))
ke    = (input("Konversi ke (C/F/K):"))
hasil = konversi_suhu(nilai, dari, ke)
print(f"Hasil konversi Suhu :")
print(f"{nilai}°{dari.upper()}->{hasil}°{ke.upper()}")
