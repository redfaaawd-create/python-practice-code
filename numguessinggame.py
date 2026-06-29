import random
import pandas as pd
import os


def num_guess():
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



def best_score():
    filen = "attempt.xlsx"
    if not os.path.isfile(filen):
        print(f"File '{filen}' not found.")
        return
    df = pd.read_excel(filen)
    if df.empty:
        print("No data found.")
        return
    if 'Attempts' not in df.columns:
        print("Column 'Attempts' not found in the file.")
        return
    best_row = df.loc[df['Attempts'].idxmin()]
    print(f"Best Score: {best_row['Name']} with {best_row['Attempts']} attempts.")


while True:
    print("NUMBER GUESSING GAME-----")
    print("CHOOSE ONE OF THE OPTIONS TO PROCEED TO NEXT SCREEN______")
    print("1. Start the game")
    print("2. show the best score")



    choice = input("Enter your choice (1-2): ")

    if choice == '1':
        num_guess()
    elif choice == "2":
        best_score()
