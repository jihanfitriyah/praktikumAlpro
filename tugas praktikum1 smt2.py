# 2 list yang menampung data integer
nim = [2024520055,202520055]
tahun_kuliah = [2024,2025]
print("NIM:",nim[0],"Berkuliah di Tahun",tahun_kuliah[0],"dan")
print("NIM:",nim[1],"Berkuliah di Tahun",tahun_kuliah[1])
print()
# 2 tuple yang menampung data string
data_mhs1=("Jihan","Sermes Ggv")
data_mhs2=("Bahlil","Jaksel denpasar No.6")
print("Mahasiswa dengan Nama:",data_mhs1[0],"bertempat tinggal di",data_mhs1[1],", sedangkan Mahasiswa dengan Nama:",data_mhs2[0],"ber tempat tinggal di:",data_mhs2[1])
print()
# 2 set yang menampung data berbeda
mhs1={"jihan",2025520055}
mhs2={"Bahlil",2030520090}
print("Mahasiswa dengan identitas:",*mhs1,", lebih unggul daripada Mahasiswa dengan Identitas:",*mhs2)

#membuat dictionary buku
buku = {
    "judul":"Cantik Itu Luka",
    "penulis":"Eka Kurniawan",
    "tahun terbit": 2002
}
print()
print("Sebelum ditambah:",buku)
#menambah key-value = penerbit
buku["penerbit"]="Gramedia Pustaka Utama"
print("Setelah ditambah:",buku)
print()
#menggunakan perulangan
for k, v in buku.items():#untuk ambil key-value sekaligus
    print (k,": ",v)
