def bubble_sort (arr):
    n = len(arr)
    for i in range (0,n-1):
        for j in range (i+1,n):
            if arr [i]>arr[j]:
                arr[i],arr[j]=arr[j],arr[i]
    return arr
data=[2025520012,2025520014,2025520032,2025520023,2025520029,2025520034,2025520017,2025520021,2025520028,2025520007,
      2025520002,2025520004,2025520013,2025520016,2025520009,2025520015,2025520037,2025520022,2025520001,2025520018]
print("NIM angkatan 2025 sebelum di urut: ", data)
bubble_sort(data)
print ("NIM angkatan 2025 sesudah di urut(bubble sort): ")
a = len(data)
tengah = (a+1)//2
for i in range (tengah):
    kolom1=data[i]
    if (i+tengah)< a:
        kolom2=data[i+tengah]
        print(f"{kolom1:<10} {kolom2}")
    else:
        print(f"{kolom1:<10}")

def selection_sort(angka):
    n = len(angka)
    for i in range(n):
        idx_min = i
        for j in range(i + 1, n):
            if angka[j] < angka[idx_min]:
                idx_min = j 
        angka[i], angka[idx_min] = angka[idx_min], angka[i]
    return angka

data = [2025520012,2025520014,2025520032,2025520023,2025520029,2025520034,2025520017,2025520021,2025520028,2025520007,
      2025520003,2025520004,2025520013,2025520016,2025520009,2025520015,2025520037,2025520022,2025520001,2025520018]
print("NIM angkatan2025 sebelum di urut:", data)
selection_sort(data)
print("NIM angkatan 2025 sesudah diurut(selection sort):", )
a = len(data)
tengah = (a+1)//2
for i in range (tengah):
    kolom1=data[i]
    if (i+tengah)< a:
        kolom2=data[i+tengah]
        print(f"{kolom1:<10} {kolom2}")
    else:
        print(f"{kolom1:<10}")


def bubble_sort1 (huruf):
    n = len(huruf)
    for i in range (0,n-1):
        for j in range (i+1,n):
            if huruf [i]["Nama"]>huruf[j]["Nama"]:
                huruf[i],huruf[j]=huruf[j],huruf[i]
    return huruf
# Uji coba
datamhs= [
    {"Nim":"2025520025", "Nama":"RIZKA AULIYA"},
    {"Nim":"2025520008", "Nama":"R. MYZAD ASKIN UBAIDILLAH"},
    {"Nim":"2025520074", "Nama":"MUH. ABDULLAH MUKTI "},
    {"Nim":"2025520001", "Nama":"MOH SAHBAAN WILDAN PRATAMA"},
    {"Nim":"2025520038", "Nama":"BELGIS PUTRI A"},
    {"Nim":"2025520012", "Nama":"NAILA INDRIANI KARTIKA SARI"},
    {"Nim":"2025520004", "Nama":"NAUFAL ALIF FARHAN"},
    {"Nim":"2025520054", "Nama":"FARA AMELIA E.O"},
    {"Nim":"2025520010", "Nama":"DINY IRSYADIYATUL I"},
    {"Nim":"2025520033", "Nama":"ABBAD ADIL"},
    {"Nim":"2025520020", "Nama":"AHMAD SAHIR"},
    {"Nim":"2025520006", "Nama":"ACH. FIRMAN YASIN"},
    {"Nim":"2025520045", "Nama":"HAMDAN ROMADHON"},
    {"Nim":"2025520015", "Nama":"NADILA SALWANISYA"},
    {"Nim":"2025520029", "Nama":"LINDA HANITA DEWI"}
]

print("Sebelum:", datamhs)
bubble_sort1(datamhs)
print("Sesudah:")
a = len(datamhs)
tengah = (a+1)//2
for i in range (tengah):
    kolom1=f"{datamhs[i]["Nama"]}-{datamhs[i]["Nim"]}"
    if (i+tengah)< a:
        kolom2=f"{datamhs[i+tengah]["Nama"]}-{datamhs[i+tengah]["Nim"]}"
        print(f"{kolom1:<50} {kolom2}")
    else:
        print(f"{kolom1:<50}")
