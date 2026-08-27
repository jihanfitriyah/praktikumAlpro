# ==============================
# SISTEM BOOKING HOTEL SIMPEL
# ==============================

# DATA KAMAR
kamar = {
    101: {"tipe": "Standard", "harga": 300000, "status": "Kosong"},
    102: {"tipe": "Standard", "harga": 300000, "status": "Kosong"},
    201: {"tipe": "Deluxe",   "harga": 475000, "status": "Kosong"},
    202: {"tipe": "Deluxe",   "harga": 475000, "status": "Kosong"},
    301: {"tipe": "Suite",    "harga": 700000, "status": "Kosong"}
}

# METODE PEMBAYARAN
metode_pembayaran = ["Cash💰", "Transfer💳", "E-Wallet📱"]

# DATA LAYANAN HOTEL
layanan_hotel = {
    1: {"nama": "Room Service👨🏼‍🔧", "harga": 100000},
    2: {"nama": "Laundry👕",      "harga": 50000},
    3: {"nama": "Spa🧖🏻‍♀️🧖🏻",          "harga": 200000},
    4: {"nama": "Breakfast🍽️",    "harga": 75000}
}

# NOMOR BOOKING
nomor_booking = 1


# ==============================
# TAMPILKAN KAMAR
# ==============================
def tampilkan_kamar():
    print("\nDaftar Kamar:")
    print("No | Tipe     | Harga | Status")
    print("--------------------------------")
    for no, data in kamar.items():
        print(f"{no} | {data['tipe']:8} | {data['harga']} | {data['status']}")


# ==============================
# HITUNG DISKON
# ==============================
def hitung_diskon(total, malam):
    if malam >= 7:
        return total * 0.20
    elif malam >= 3:
        return total * 0.10
    else:
        return 0


# ==============================
# PROSES PEMBAYARAN
# ==============================
def proses_pembayaran(total):
    print("\nMetode Pembayaran:")
    for i, m in enumerate(metode_pembayaran, start=1):
        print(f"{i}. {m}")

    pilih = int(input("Pilih pembayaran(1/2/3): "))

    if pilih == 1:
        bayar = int(input("Uang dibayar: Rp "))
        if bayar < total:
            print("❌ Uang tidak cukup!")
            return False
        kembalian = bayar - total
        print(f"Kembalian: Rp, {kembalian:,}")
        return True

    else:  # Transfer / E-Wallet
        # KODE VALIDASI KASIR (SIMULASI)
        import random
        KODE_KASIR = random.randint(1000,20000)
        print("Kode:",KODE_KASIR)
        kode = int(input("Masukkan kode validasi kasir: "))
        if kode == KODE_KASIR:
            print("Pembayaran berhasil diverifikasi kasir ✅")
            return True
        else:
            print("❌ Validasi kasir gagal!")
            return False


# ==============================
# BOOKING HOTEL
# ==============================
def booking_hotel():
    global nomor_booking

    print("\n=== BOOKING HOTEL ===")
    nama = input("Nama Pemesan: ")
    check_in = input("Tanggal Check-in (DD/MM/YYYY): ")
    check_out = input("Tanggal Check-out (DD/MM/YYYY): ")

    tampilkan_kamar()
    no_kamar = int(input("Pilih nomor kamar: "))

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
    print(f"No Booking : {nomor_booking}")
    print(f"Nama       : {nama}")
    print(f"No Kamar   : {no_kamar}")
    print(f"Total Bayar: Rp {total:,}")

    if input("Lanjut pembayaran? (y/n): ").lower() == "y":
        if proses_pembayaran(total):
            kamar[no_kamar]["status"] = "Terisi"
            nomor_booking += 1
            print("Booking berhasil ✅")
    else:
        print("Booking dibatalkan.")


# ==============================
# LAYANAN HOTEL (BAYAR LANGSUNG)
# ==============================
def layanan_tambahan():
    print("\n=== LAYANAN HOTEL ===")
    tampilkan_kamar()

    no_kamar = int(input("Masukkan nomor kamar: "))

    if no_kamar not in kamar or kamar[no_kamar]["status"] == "Kosong":
        print("Kamar tidak valid!")
        return

    print("\nDaftar Layanan:")
    for i, l in layanan_hotel.items():
        print(f"{i}. {l['nama']} - Rp {l['harga']}")

    pilih = int(input("Pilih layanan: "))
    jumlah = int(input("Jumlah layanan: "))

    total = layanan_hotel[pilih]["harga"] * jumlah

    print("\n--- RINCIAN LAYANAN ---")
    print(f"Kamar   : {no_kamar}")
    print(f"Layanan : {layanan_hotel[pilih]["nama"]}")
    print(f"Total   : Rp. {total:,}")

    if input("Konfirmasi pembayaran layanan? (y/n): ").lower() == "y":
        if proses_pembayaran(total):
            print("Layanan berhasil dibayar ✅")
    else:
        print("Layanan dibatalkan.")


# ==============================
# CHECK-OUT KAMAR
# ==============================
def checkout_kamar():
    print("\n=== CHECK-OUT KAMAR ===")
    tampilkan_kamar()

    no_kamar = int(input("Masukkan nomor kamar: "))

    if no_kamar not in kamar:
        print("Nomor kamar tidak ditemukan!")
    elif kamar[no_kamar]["status"] == "Kosong":
        print("Kamar sudah kosong!")
    else:
        kamar[no_kamar]["status"] = "Kosong"
        print(f"Kamar {no_kamar} berhasil check-out ✅")
        print("           Terimakasih Telah Menginap Di hotel Kami")
        print("                  🌟Kenyamanan Anda Nomor 1🌟")
        print("Jika Ada ketidaknyamanan Silahkan Melakukan Pengaduan ke no:12345")

# ==============================
# PROGRAM UTAMA
# ==============================
while True:
    print("\n")
    print("🙏🏻Selamat Datang Di Hotel Sadjakin🙏🏻")
    print("   🌟Kenyamanan Anda Nomor satu🌟")
    print(" Silahkan Memilih Menu Yang Tersedia")
    print("\n======== MENU ========")
    print("1. Booking Hotel")
    print("2. Lihat Status Kamar")
    print("3. Layanan Hotel")
    print("4. Check-out Kamar")
    print("5. Keluar")

    menu = input("Pilih menu (1-5): ")

    if menu == "1":
        booking_hotel()
    elif menu == "2":
        tampilkan_kamar()
    elif menu == "3":
        layanan_tambahan()
    elif menu == "4":
        checkout_kamar()
    elif menu == "5":
        print("\n")
        print("             🌟Terimakasih Telah Menginap Di hotel Kami🌟")
        print("                    Kenyamanan Anda Nomor 1")
        print("Jika Ada ketidaknyamanan Silahkan Melakukan Pengaduan ke no:12345")
        break
    else:
        print("Menu tidak valid!")