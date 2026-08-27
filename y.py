usia_input = input("Masukkan usia anggota: ")
lama_input = input("Masukkan lama keanggotaan (tahun): ")
keluarga_input = input("Masukkan jumlah anggota keluarga aktif: ")

if usia_input == "" or lama_input == "":
    print("Data anggota belum lengkap")
else:
    usia = int(usia_input)
    lama_keanggotaan = int(lama_input)
    jumlah_keluarga_aktif = int(keluarga_input)

    insentif = 0
    bonus_loyalitas = 0

    if usia >= 55:
        match jumlah_keluarga_aktif:
            case 0:
                insentif = 500_000
            case 1:
                insentif = 600_000
            case 2:
                insentif = 700_000
            case 3:
                insentif = 800_000
            case _:
                insentif = 900_000

    else:
        if lama_keanggotaan == 3:
            insentif = 250_000 
        elif lama_keanggotaan < 3 and lama_keanggotaan > 0 :
            insentif = 150_000
        else:
            match jumlah_keluarga_aktif:
                case 0:
                    insentif = 500_000
                case 1:
                    insentif = 600_000
                case 2:
                    insentif = 700_000
                case 3:
                    insentif = 800_000
                case _:
                    insentif = 900_000

    if lama_keanggotaan > 25:
        bonus_loyalitas = 300_000

    total_insentif = insentif + bonus_loyalitas

    print("\n=== HASIL PERHITUNGAN INSENTIF ===")
    print(f"Usia anggota              : {usia} tahun")
    print(f"Lama keanggotaan          : {lama_keanggotaan} tahun")
    print(f"Jumlah keluarga aktif     : {jumlah_keluarga_aktif}")
    print(f"Insentif utama            : Rp {insentif:,}")
    print(f"Bonus loyalitas           : Rp {bonus_loyalitas:,}")
    print(f"Total insentif diterima   : Rp {total_insentif:,}")