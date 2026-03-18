import random
from unittest import result
def roll_dice():
    return random.randint(1, 6)
def main():
    print("Welcome to the dice rolling simulator!")
    while True:
        roll = input("Do you want to roll the dice? (yes/no): ")
        if roll.lower() == 'yes':
            selected_number = int(input("Select a number between 1 to 6: "))
            if selected_number in range(1, 6):
                roll_result = roll_dice()
                print(f"You rolled a {roll_result}!")
        else:

            print("Thank you for visiting the dice rolling simulator. GoodBye!")
        break
if __name__ == "__main__":
    main()           