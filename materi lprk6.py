def sapa():
    print("Halo! Selamat datang di bumi!")
sapa()

def tambah(a, b):
    hasil = a + b
    return hasil
print(tambah(5, 3))

def sapa_nama(nama="Programmer"):
    print(f"Halo, {nama}!")

sapa_nama()          
sapa_nama("Jihan")   

hari = 7

match hari:
    case 1:
        nama_hari = "Senin"
    case 2:
        nama_hari = "Selasa"
    case 3:
        nama_hari = "Rabu"
    case 4:
        nama_hari = "Kamis"
    case 5:
        nama_hari = "Jumat"
    case 6:
        nama_hari = "Sabtu"
    case 7:
        nama_hari = "Minggu"
    case _:  # default case
        nama_hari = "Hari tidak valid"

print(f"Hari ke-{hari}: {nama_hari}")

hari = 6

if hari == 1:
    nama_hari = "Senin"
elif hari == 2:
    nama_hari = "Selasa"
elif hari == 3:
    nama_hari = "Rabu"
elif hari == 4:
    nama_hari = "Kamis"
elif hari == 5:
    nama_hari = "Jumat"
elif hari == 6:
    nama_hari = "Sabtu"
elif hari == 7:
    nama_hari = "Minggu"
else:
    nama_hari = "Hari tidak valid"

print(f"Hari ke-{hari}: {nama_hari}")