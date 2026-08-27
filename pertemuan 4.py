a = 15
b = 3

# operator perbandingan
sama_dengan = (a==b)
tidak_sama = (a != b)
lebih_kecil = (a < b)
lebih_besar = (a > b)
lebih_kecil_sama = (a <= b)
lebih_besar_sama = (a >= b)

# AND - kedua kondisi harus True
umur = 19
punya_sim = True
boleh_nyetir = (umur >= 17) and punya_sim  # True

# OR - salah satu kondisi True sudah cukup
hari_libur = True
sakit = False
tidak_kerja = hari_libur or sakit  # True

# NOT - membalik nilai boolean
aktif = True
tidak_aktif = not aktif  # False

umur = 18
if umur >= 17:
    print("Selamat!")
    print(f"Umur anda:", umur, "tahun ")
    print(f"Anda sudah bisa membuat SIM")

print("="*50)
nilai = 75

if nilai >= 70:
   print("Nilai anda =", nilai )
   print("Selamat! Anda LULUS")
else:
    print("Maaf, Anda TIDAK LULUS")
    print("Silakan mengulang")

print("=== SISTEM LOGIN ===")
#Data login yang benar
username_benar = "Meow qyut 35353"
password_benar = "Meow qyut_223"

#TODO: input dari user
username = input("Username: ")
password = input("Password: ")

#TODO: Cek login
if username == username_benar and password == password_benar:
    print("✅ Login berhasil!")
    print("Selamat datang di sistem!")
else:
    print("❌ Username dan password salah!")



