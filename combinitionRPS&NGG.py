import random
import pandas as pd
import os
def rps():

    choices = ["rock", "paper", "scissors"]

    while True:
        user_choice = input("Enter rock, paper, or scissors (or 'q' to quit): ").lower()
        if user_choice == "q":
            print("Thanks for playing!")
            break
        if user_choice not in choices:
            print("Invalid choice. Try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
        elif (
                (user_choice == "rock" and computer_choice == "scissors") or
                (user_choice == "paper" and computer_choice == "rock") or
                (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("You win!")
        else:
            print("You lose!")


def numguessing():
    number_to_guess = random.randint(1, 10)
    file_name = "attempt.xlsx"
    attempts = 0
    name = input("write your name: ")

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Please enter a number between 1 and 10.")
            elif guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")

            else:

                new_data = pd.DataFrame([[name, attempts]], columns=["Name", "Attempts"])
                if os.path.exists(file_name):
                    existing_df = pd.read_excel(file_name)

                    updated_df = pd.concat([existing_df, new_data], ignore_index=True)
                else:
                    updated_df = pd.DataFrame([attempts])

                updated_df.to_excel(file_name, index=False)

                print(f"Congratulations! You guessed the number in {attempts} tries.")
                break



        except ValueError:
            print("Please enter a valid number.")


print("NUMBERGUESSING")
print("ROCKPAPERSCISSORS")
print("if you want the first option then click 1 and if you want second option then click 2")
chooseoption = input("Which game do you want to play: ")

if chooseoption == "1":
    numguessing()

else:
    rps()


