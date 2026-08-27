import random
import time

print("========================================")
print("         ✨GOLD GACHA EVENT✨   ")
print("========================================")
print("Tema : GOLD FOR GOLDEN LIFE🪄💰 ")
print("========================================\n")



# DROP RATE DALAM PERSEN
drop_list = {
    "Legendary": 1,
    "Epic"     : 5,
    "Rare"     : 15,
    "Uncommon"  :30,
    "Common"   :49
}

drop_rates = {
    "Emas 24K": 1,  # Legendary
    "Emas 22K": 5,  # Epic
    "Emas 20K": 15, # Rare
    "Emas 18K": 30, # Uncommon
    "Emas 14K": 49  # Common
}

items = list(drop_rates.keys())
weights = list(drop_rates.values())

# --- SYSTEM ---
tokens = 100          # jumlah token awal
pity = 0              # counter pity
hard_pity = 100       # hard pity limit
history = []

# Fungsi gacha satu kali
def gacha_once(pity):
    # Cek hard pity auto legendary
    if pity == hard_pity:
        return "Emas 24K", 0

    hasil = random.choices(items, weights=weights, k=1)[0]
    if "Emas 24K" in hasil:
        return hasil, 0  # reset pity
    else:
        return hasil, pity + 1


# Menu utamanya
while tokens > 0:
    print("========================================")
    print("       🎯 DROP RATE (BANNER INFO)")
    print("----------------------------------------")
    for i, r in drop_list.items():
        print(f"{i:<28}: {r}%")
    print("----------------------------------------")
    print(f"🔥 Pity: {pity} / {hard_pity}")
    print("----------------------------------------")
    print(f"Token : 💲{tokens}")
    print("\nMenu:")
    print("1. Gacha 1x (💲1 token)")
    print("2. Gacha 10x (💲10 token)")
    print("3. Lihat Riwayat")
    print("4. Keluar")
    
    pilihan = input("Pilih menu: ")

    # --- GACHA 1X ---
    if pilihan == "1":
        if tokens < 1:
            print("❌ Token tidak cukup!")
            continue
        tokens -= 1
        hasil, pity = gacha_once(pity)
        history.append(hasil)
        print("\n🎯 Hasil Gacha 1x:", hasil)
        if "Emas 24K" in hasil:
            print("\n🌟 KAMU MENDAPATKAN EMAS 24K 🌟")
            break

    # --- GACHA 10X ---
    elif pilihan == "2":
        if tokens < 10:
            print("❌ Token tidak cukup!")
            continue

        tokens -= 10
        print("\n🚀 Melakukan Gacha 10x...")
        time.sleep(1)

        dapat_legendary = False

        for i in range(10):
            hasil, pity = gacha_once(pity)
            history.append(hasil)
            print(f"Pull {i+1:2d} → {hasil}")

        if "Emas 24K" in hasil:
            print("\n🌟 GOLD 24K DIDAPAT DALAM 10X GACHA! 🌟")
            break

    # --- LIHAT RIWAYAT ---
    elif pilihan == "3":
        print("\n📜 RIWAYAT GACHA:")
        if not history:
            print("(Belum ada riwayat)")
        else:
            for i, item in enumerate(history, 1):
                print(f"{i:2d}. {item}")
        print()

    # --- KELUAR ---
    elif pilihan == "4":
        print("\nKeluar dari simulasi...")
        break

    else:
        print("❌ Menu tidak valid!")

# --- END ---
if tokens == 0:
    print("\n💀 Token habis! Gacha berakhir.")
elif any("Emas 24K" in x for x in history):
    print("\n🏆 Selamat! Kamu berhasil mendapatkan item Langka!")
else:
    print("\nKeluar tanpa mendapatkan GOLD 24K.")