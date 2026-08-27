import random

print("=== SELAMAT DATANG DI PERMAINAN INI ===")
def tentukan_pemenang(player_choice, computer_choice):
    match (player_choice, computer_choice):
        case ("rock", "scissors") | ("paper", "rock") | ("scissors", "paper"):
            return "Horee Anda MENANG! "
        case ("scissors", "rock") | ("rock", "paper") | ("paper", "scissors"):
            return "Yahhh Komputer MENANG! "
        case (p, c) if p == c:
            return "SERI! 🤝"
        case _:
            return "Pilihan tidak valid!"

def main():
    print("Pilihan: rock, paper, scissors")
    player_choice = input("Pilihan Anda: ").lower()

    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    print(f"Komputer memilih: {computer_choice}")

    hasil = tentukan_pemenang(player_choice, computer_choice)
    print(hasil)

main()