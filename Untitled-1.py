print("=== SISTEM LOGIN TikTok ===")

# Data login yang benar
username_benar = "popo barbi3"
email_benar = "abidahjihan27@gmail.com"
password_benar = "181006"
phone_benar = "087881205089"

# Input dari user
Username = input("🔖 Username: ")
Email = input("📧 Email: ")
Password = input("🔐 Password: ")
Phone = input("☎  Phone: ")


if Username == username_benar:
    # Jika Username benar, cek Email
    if Email == email_benar:
    # Jika Email benar, cek Password
        if Password == password_benar:
    # Jika Password benar, cek Phone
            if Phone == phone_benar:
             print("Login berhasil!")
             print("Selamat datang di sistem!")
            else:
               print("Phone salah!")
        else:
            print("Password salah!")
    else:
        print("Email salah!")
else:
    print(" Username salah!")