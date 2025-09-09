import random
import os

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Select which dice you want to roll:")
        print("1 - d4")
        print("2 - d6")
        print("3 - d8")
        print("4 - d10")
        print("5 - d12")
        print("6 - d20")
        print("7 - d100")
        response = input(": ")
        os.system('cls' if os.name == 'nt' else 'clear')
        if response in ['1', '2', '3', '4', '5', '6', '7']:
            sides = int(response) * 2 + 2 if response != '7' else 100
            roll = random.randint(1, sides)
            print(f"You rolled a {roll}")
            input("Press Enter to roll again...")
        else:
            print("Invalid selection. Please choose a number from 1 to 7.")
            input()
main()
