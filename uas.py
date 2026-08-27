# ==============================
# SISTEM BOOKING HOTEL SIMPEL
# ==============================

kamar = {
    101: {"tipe": "Standard", "harga": 300000, "status": "Kosong"},
    102: {"tipe": "Standard", "harga": 300000, "status": "Kosong"},
    201: {"tipe": "Deluxe",   "harga": 450000, "status": "Kosong"},
    202: {"tipe": "Deluxe",   "harga": 450000, "status": "Kosong"},
    301: {"tipe": "Suite",    "harga": 700000, "status": "Kosong"}
}

metode_pembayaran = ["Cash", "Transfer", "E-Wallet"]
nomor_booking = 1

def tampilkan_kamar():
    print("\nDaftar Kamar:")
    print("No | Tipe     | Harga | Status")
    print("--------------------------------")
    for no, data in kamar.items():
        print(f"{no} | {data['tipe']:8} | {data['harga']} | {data['status']}")

def hitung_diskon(total, malam):
    if malam >= 7:
        return total * 0.20
    elif malam >= 3:
        return total * 0.10
    else:
        return 0

def simpan_file(data):
    with open("data_booking.txt", "a") as file:
        file.write(data + "\n")
        file.write("-" * 45 + "\n")

def booking_hotel():
    global nomor_booking

    print("\n=== BOOKING HOTEL ===")
    nama = input("Nama Pemesan: ")
    check_in = input("Tanggal Check-in (DD/MM/YYYY): ")
    check_out = input("Tanggal Check-out (DD/MM/YYYY): ")

    tampilkan_kamar()
    no_kamar = int(input("\nPilih nomor kamar: "))

    if no_kamar not in kamar:
        print("Nomor kamar tidak tersedia!")
        return

    if kamar[no_kamar]["status"] == "Terisi":
        print("Kamar sudah terisi!")
        return

    malam = int(input("Jumlah malam menginap: "))

    subtotal = kamar[no_kamar]["harga"] * malam
    diskon = hitung_diskon(subtotal, malam)
    total = subtotal - diskon

    print("\n--- RINCIAN BOOKING ---")
    print("No Booking :", nomor_booking)
    print("Nama       :", nama)
    print("No Kamar   :", no_kamar)
    print("Total Bayar: Rp", int(total))

    for i, m in enumerate(metode_pembayaran, start=1):
        print(f"{i}. {m}")
    pembayaran = metode_pembayaran[int(input("Pilih pembayaran: ")) - 1]

    if input("Konfirmasi booking? (y/n): ").lower() == "y":
        kamar[no_kamar]["status"] = "Terisi"

        simpan_file(
            f"No Booking : {nomor_booking}\n"
            f"Nama       : {nama}\n"
            f"No Kamar   : {no_kamar}\n"
            f"Total      : Rp {int(total)}\n"
            f"Pembayaran : {pembayaran}"
        )

        nomor_booking += 1
        print("Booking berhasil ✅")
    else:
        print("Booking dibatalkan.")

def checkout_kamar():
    print("\n=== CHECK-OUT KAMAR ===")
    tampilkan_kamar()

    no_kamar = int(input("Masukkan nomor kamar yang check-out: "))

    if no_kamar not in kamar:
        print("Nomor kamar tidak ditemukan!")
    elif kamar[no_kamar]["status"] == "Kosong":
        print("Kamar sudah kosong!")
    else:
        kamar[no_kamar]["status"] = "Kosong"
        print(f"Kamar {no_kamar} berhasil check-out dan sekarang KOSONG ✅")

# ==============================
# PROGRAM UTAMA
# ==============================
while True:
    print("👨🏻‍💼👩🏻‍💼 Selamat Datang Di Hotel Sadjakin 👨🏻‍💼👩🏻‍💼")
    print("Kenyamanan Anda Nomor satu")
    print("\n===== MENU =====")
    print("1. Booking Hotel")
    print("2. Lihat Status Kamar")
    print("3. Check-out Kamar")
    print("4. Keluar")

    menu = input("Pilih menu (1/2/3/4): ")

    if menu == "1":
        booking_hotel()
    elif menu == "2":
        tampilkan_kamar()
    elif menu == "3":
        checkout_kamar()
    elif menu == "4":
        print("Terima kasih 🙏")
        break
    else:
        print("Menu tidak valid!")