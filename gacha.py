import random
import time

print("========================================")
print("         ✨GOLD GACHA EVENT✨   ")
print("========================================")
print("Tema : GOLD FOR GOLDEN LIFE🪄💰 ")
print("========================================\n")

# DROP RATE DALAM PERSEN (harus berjumlah ~100)
drop_list = {
    "Legendary": 3,
    "Epic"     : 5,
    "Rare"     : 15,
    "Uncommon" : 30,
    "Common"   : 47
}

# Item konkret per rarity
drop_rates = {
    "Legendary": ["logam mulia 24K🎖    (Legendary)", "cincin 24K💍        (Legendary)"],
    "Epic"     : ["logam mulia 22K🎖    (Epic)", "cincin 22K💍        (Epic)"],
    "Rare"     : ["logam mulia 20K🎖    (Rare)", "cincin 20K💍        (Rare)"],
    "Uncommon" : ["logam mulia 18K🎖    (Uncommon)", "cincin 18K💍        (Uncommon)"],
    "Common"   : ["logam mulia 14K🎖    (Common)", "cincin 14K💍        (Common)"]
}

# Daftar rarity (keys) dan bobot (weights) untuk random.choices
items = list(drop_list.keys())
weights = list(drop_list.values())

# --- SYSTEM ---
tokens = 100          # jumlah token awal
pity = 0              # counter pity (jumlah pull sejak terakhir dapat Legendary)
hard_pity = 100       # hard pity limit (setelah mencapai ini, auto Legendary)
history = []

# Fungsi gacha satu kali
def gacha_once(current_pity):
    # Jika sudah sampai atau melewati hard pity -> hadiah Legendary pasti
    if current_pity >= hard_pity:
        rarity = "Legendary"
        item = random.choice(drop_rates[rarity])
        return item, 0  # reset pity setelah Legendary

    # Pilih rarity berdasarkan bobot
    rarity = random.choices(items, weights=weights, k=1)[0]
    # Pilih item spesifik dari rarity yang dipilih
    item = random.choice(drop_rates[rarity])

    # Jika rarity Legendary -> reset pity, kalau bukan -> tambah pity
    if rarity == "Legendary":
        return item, 0
    else:
        return item, current_pity + 1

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
    
    pilihan = input("Pilih menu: ").strip()

    # --- GACHA 1X ---
    if pilihan == "1":
        if tokens < 1:
            print("❌ Token tidak cukup!")
            continue
        tokens -= 1
        hasil, pity = gacha_once(pity)
        history.append(hasil)
        print("\n🎯 Hasil Gacha 1x:", hasil)
        if any("24K" in h for h in history[-1:]):  # langsung cek item terakhir
            if "logam mulia 24K" in hasil or "cincin 24K" in hasil:
                print("\n🌟 KAMU MENDAPATKAN EMAS 24K (Legendary)! 🌟")
                break

    # --- GACHA 10X ---
    elif pilihan == "2":
        if tokens < 10:
            print("❌ Token tidak cukup!")
            continue

        tokens -= 10
        print("\n🚀 Melakukan Gacha 10x...")
        time.sleep(1)

        got_legendary = False

        for i in range(10):
            hasil, pity = gacha_once(pity)
            history.append(hasil)
            print(f"Pull {i+1:2d} → {hasil}")
            # kalau Legendary, tandai
            if hasil in drop_rates["Legendary"]:
                got_legendary = True

        if got_legendary:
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
elif any(x in drop_rates["Legendary"] for x in history):
    print("\n🏆 Selamat! Kamu berhasil mendapatkan item Langka (Legendary)!")
else:
    print("\nKeluar tanpa mendapatkan GOLD 24K.")
