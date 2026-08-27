print("="*25)
print("      Log In TikTok      ")
print("="*25)

# Data login yang benar
username = "popo barbie"
email = "abidahjihan27@gmail.com"
phone = "087881205081"
pin = "0987"

print("Masukkan Email")
Email = input("Email: ")
Username = input("Username: ")
Password = input("Password: ")
Phone = input("Phone: ")
if Email == email and Username == username and Password == pin and Phone == phone:
    print("✅ Login berhasil!")
    print("Selamat Anda Memasuki laman TikTok")
else:
    print("❌ Username dan password salah!")