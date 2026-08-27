
print("=== GRADE CONVERTER DENGAN FUNGSI & MATCH-CASE ===")

def konversi_grade(nilai):
    match nilai:
        case n if 70 <= n <= 100:
            grade = "A"
            predikat = "Excellent"
        case n if 60 <= n < 70:
            grade = "B"
            predikat = "Good"
        case n if 50 <= n < 60:
            grade = "C"
            predikat = "Satisfactory"
        case n if 40 <= n < 50:
            grade = "D"
            predikat = "Sufficient"
        case n if 30 <= n < 40:
            grade = "E"
            predikat = "Unsatisfactory, you failed"
        case n if 0 <= n < 30:
            grade = "F"
            predikat = "Unsatisfactory, you failed"
        case _:
            grade = "Invalid"
            predikat = "Nilai di luar rentang"
    return grade, predikat

 
def main():
        nilai = float(input("Masukkan nilai (0-100): "))
        grade, predikat = konversi_grade(nilai)
        print("\n==NILAI ANDA ADALAH==")
        print(f"Nilai    : {nilai}")
        print(f"Grade    : {grade}")
        print(f"Predikat : {predikat}")
main()