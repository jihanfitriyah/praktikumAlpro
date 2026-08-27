n= int(input("silahkan masukkan panjang array yang anda inginkan :"))
a=[]
for x in range (0,n):
    nilai = int(input("silahkan ketikkan data ke-"+ str(x) + ":"))
    a.append(nilai)
print("data sebelum diurut:")
print(a)
