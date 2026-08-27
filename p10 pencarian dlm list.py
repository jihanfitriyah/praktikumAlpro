print("=== PENCARIAN DALAM LIST ===")

# TODO: Data buah-buahan
buah_list = ["apel", "jeruk", "pisang", "mangga", "anggur", "semangka"]

# TODO: Tampilkan list
print ("Daftar buah:")
for i, buah in enumerate(buah_list):
    print(f"{i+1}. {buah}")

# TODO: Input buah yang dicari
cari = input("\nCari buah: ")
cari_lagi = cari.lower()

# TODO: Pencarian
ditemukan = False
posisi_list = []

for i, buah in enumerate(buah_list):
    if buah.lower() == cari_lagi:
        ditemukan = True
        posisi_list.append(i + 1)

# TODO: Tampilkan hasil
if ditemukan:
    print(f"✅ '{cari}' ditemukan di posisi: {', '.join(map(str, posisi_list))}")
    print(f"dengan kata yang benar adalah: {cari_lagi.lower()}")
else:
    print(f"❌ '{cari}' tidak ditemukan dalam list")
    # TODO: Tampilkan buah yang mirip
    print("\nBuah Yang Mengandung / Mirip Kata Tersebut Adalah:")
    import difflib # untuk mencari buah dengan typo 
    fuzzy = difflib.get_close_matches(cari_lagi,buah_list,n=3, cutoff=0.6)
    if fuzzy:
        for buah in fuzzy:
             print(f"- {buah}")
    else:
     print("Tidak ada buah yang mirip")