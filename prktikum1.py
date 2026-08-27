# list
nama=["jihan","edo","ubed"]
print("list awal:", nama)
print("Buah Kedua:", nama[1])
# tambah elemen
nama.append("anis")
print("setelah ditambah:", nama)
#hapus elemen
nama.remove("ubed")
print("setelah dihapus;", nama)
# mengubah elemen
nama[2]="alea"
print("setelah diubah:", nama)
#menampilkan data dengan perulangan(data akan di print berurut kebawah)
for n in nama:
    print(n)

#membuat tuple
koordinat = (10,20,30)
print ("Tuple awal:", koordinat) 
#mengakses elemen tuple
print("Sumbu Y:", koordinat[0])

#membuat set (akan ada data double dan yang di cetak hanya 1)
keranjang = {"apel","pisang","jeruk","apel"}
print(keranjang)
#menambah elemen
keranjang.add("mangga")
print("setelah ditambah:", keranjang)
#menghapus elemen
keranjang.remove("mangga")
print("setelah dihapus:", keranjang)
#perulangan set(akan ter print urut ke bawah)
print("Buah dalam keranjang:")
for buah in keranjang:
    print(buah)

#membuat dictionary
mahasiswa = {
    "nama":"jihan",
    "nim":"2025520055",
    "jurusan":"Informatika",
    "ipk":3.6
}
print("Data Mahasiswa:",mahasiswa)

#mengakses nilai menggunakan key
print("nama:",mahasiswa["nama"])

#mengubah nilai
mahasiswa["ipk"]= 3.9
print("ipk mahasiswa baru:", mahasiswa["ipk"])

#menambah pasangan key-value baru
mahasiswa["semester"]=4
print("setelah ditambah semester:", mahasiswa)

# menampilkan data mahasiswa
print("nama :", mahasiswa ['nama'])
print("nim :", mahasiswa ['nim'])
print("jurusan :", mahasiswa ['jurusan'])
print("Ipk :", mahasiswa ['ipk'])
print("Semester :", mahasiswa ['semester'])
print()
#menghapus key-value
del mahasiswa["jurusan"]
print (mahasiswa)
print()

#list+dictionary
mahasiswaa = [
{
    "nama":"jihan",
    "nim":"2025520055",
    "jurusan":"Informatika",
    "ipk":3.6
},{
    "nama":"lulu",
    "nim":"2025520050",
    "jurusan":"Informatika",
    "ipk":3.7
},{
    "nama":"bahlil",
    "nim":"2025520078",
    "jurusan":"Informatika",
    "ipk":2.0
}]
print(mahasiswaa[0])
print(mahasiswaa[1])
print(mahasiswaa[2])
#mengubah nilai
mahasiswaa[2]["ipk"]=2.1
print()
print(mahasiswaa[2])
#menambah key-value baru
mahasiswaa[0]['smt']=2
print()
print(mahasiswaa[0])
#menampilkan data dengan perulangan
for mhs in mahasiswaa:
    print()
    print("nama:", mhs["nama"])
    print("Nim::", mhs["nim"])
    print("Jurusan:", mhs["jurusan"])
    print("Ipk:", mhs["ipk"])
    print()
#menampilkan ipk dari salah satu dict
for mhs in mahasiswaa:
    if mhs["nama"]=="jihan":
        print("IPK:", mhs["ipk"])
        print("NIM:",mhs["nim"])
#cara singkat menampilkan salah satu key-value dari salah satu dict yang ada di dalam list
print(mahasiswaa[1].get("nim"))
#jika ingin 2 key-value
print(mahasiswaa[1].get("nim"),mahasiswaa[2].get("nim"))