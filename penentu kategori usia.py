print("=== KATEGORI USIA ===")

# TODO: Input usia
umur = int(input("Masukkan usia Anda: "))

# TODO: Tentukan kategori dan rekomendasi
if umur < 0:
    print("Usia tidak valid!")
elif umur <= 5:
    kategori = "Balita"
    rekomendasi = "Bermain dan belajar dasar"
elif umur <= 11:
    kategori = "kanak-kanak"
    rekomendasi = "Fokus belajar dan kembangkan bakat"
elif umur <= 16:
    kategori = "Remaja Awal"
    rekomendasi = "Fokus belajar dan belajar pengendalian diri"
elif umur <= 25:
    kategori = "Remaja Akhir"
    rekomendasi = " Fokus Mencari Jati Diri"
elif umur <= 35:
    kategori = "Dewasa Awal"
    rekomendasi = "Mencari Pekerjaan dan Membangun Keluarga"
elif umur <= 45:
    kategori = "Dewasa Akhir"
    rekomendasi = "Fokus Memperbaiki Ekonomi dan Fokus Kepada Keluarga"
elif umur <= 55:
    kategori = "Lansia Awal"
    rekomendasi = "Menjalani Hidup dengan Damai"
else:
    kategori = "Lansia Akhir"
    rekomendasi = "Jaga Kesehatan dan Nikmati Hidup"

print(f"Kategori: {kategori}")
print(f"Rekomendasi: {rekomendasi}")