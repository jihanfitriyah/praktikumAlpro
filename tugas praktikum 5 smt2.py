def jumlah_digit(n):
    # Basis rekursi
    if n < 10:
        return n
    
    # Langkah rekursi
    return (n % 10) + jumlah_digit(n // 10)

# Pengujian
print("9999 =", jumlah_digit(9999))
print("12345 =", jumlah_digit(12345))
print("100 =", jumlah_digit(100))

import random
# Membuat rqndom 10 angka
data = [random.randint (1, 100) for i in range(10)]

def jumlah_array(arr):
    # Basis rekursi
    if len(arr) == 0:
        return 0
    
    # Langkah rekursi
    return arr[0]+jumlah_array(arr[1:])
print ("")
print("Data array:",data)
print("Jumlah array:",jumlah_array(data))
