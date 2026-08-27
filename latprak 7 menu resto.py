print ("===MENU RESTORAN PUJASERA===")

def menu_makanan():
    print ("\n \n MENU MAKANAN PUJASERA")
    print ("a. Nasi Goreng   RP 15.000")
    print ("b. Mie Goreng    RP 15.000")
    print ("c. Gado-gado     RP 12.000")
    print ("d. Soto          RP 10.000")
    print ("e. Rujak         RP 20.000")

    submenu = input("Pilih Makanan(a/b/c/d/e): ").lower()
    match submenu:
        case "a":
            print("Anda memilih Nasi Goreng   Rp 15.000")
        case "b":
            print("Anda memilih Mie Goreng    RP 15.000")  
        case "c":
            print("Anda memilih Gado-gado     RP 12.000")
        case "d":
            print("Anda memilih Soto          RP 10.000")
        case "e":
            print("Anda memilih Rujak         RP 20.000")
        case _:
            print("piihan Tidak Valid!")

def menu_minuman():
    print ("\n \n MENU MINUMAN PUJASERA")
    print ("a. Es Teh/Teh Hangat       RP 5.000")
    print ("b. Es Jeruk/Jeruk Hangat   RP 5.000")
    print ("c. Kopi                    RP 7.000")
    print ("d. Pop ice                 RP 5.000")
    print ("e. Soda Gembira            RP 15.000")

    submenu = input("Pilih Minuman(a/b/c/d/e): ").lower()
    match submenu:
        case "a":
            print("Anda memilih Es Teh/Teh Hangat       RP 5.000")
        case "b":
            print("Anda memilih Es Jeruk/Jeruk Hangat   RP 5.000")  
        case "c":
            print("Anda memilih Kopi                    RP 7.000")
        case "d":
            print("Anda memilih Pop ice                 RP 5.000")
        case "e":
            print("Anda memilih Soda Gembira            RP 15.000")
        case _:
            print("piihan Tidak Valid!")

def main_menu():
    print ("***MENU PUJASERA***")
    print("1. MAKANAN")
    print("2. MINUMAN")
    print("3. KELUAR")
    pilihan = input ("pilih kategori(1/2/3): ")
    match pilihan:
        case "1":
            menu_makanan()
        case "2":
            menu_minuman()
        case _:
            print ("Pilihan Tidak Valid!")
main_menu()