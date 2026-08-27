print("=== PENCARIAN DALAM LIST ===")

# TODO: Data buah-buahan
buah_list = ["apel", "jeruk", "pisang", "mangga", "anggur", "semangka"]

# TODO: Tampilkan list
print("Daftar buah:")
for i, buah in enumerate(buah_list):
    print(f"{i + 1}. {buah}")

# TODO: Input buah yang dicari
cari = input("\nCari buah: ").lower()

# TODO: Pencarian exact match
ditemukan = False
posisi_list = []

for i, buah in enumerate(buah_list):
    if buah.lower() == cari:
        ditemukan = True
        posisi_list.append(i + 1)

# TODO: Tampilkan hasil exact match
if ditemukan:
    print(f"✅ '{cari}' ditemukan di posisi: {', '.join(map(str, posisi_list))}")
else:
    print(f"❌ '{cari}' tidak ditemukan dalam list")

# TODO: Tampilkan buah yang mirip (substring)
print("\nBuah yang mengandung kata tersebut:")
mirip_ditemukan = False

for buah in buah_list:
    if cari.lower() in buah.lower():
        print(f"- {buah}")
        mirip_ditemukan = True

if not mirip_ditemukan:
    print("Tidak ada buah yang mirip")