import random
def rps():

    yourpoint = 0
    aipoint = 0
    choices = ["rock", "paper", "scissors"]
    usrinp = input()
    computer_choice = random.choice(choices)

    if usrinp == "rock" and computer_choice == "paper":
        print(computer_choice)
        print("computer won the point")
        aipoint = +1

    elif usrinp == "paper" and computer_choice == "rock":
        print(computer_choice)
        print("you won the point")
        yourpoint = +1


    elif usrinp == "paper" and computer_choice == "scissors":
        print(computer_choice)
        print("computer won the point")
        aipoint = +1

    elif usrinp == "scissors" and computer_choice == "paper":
        print(computer_choice)
        print("you won the point")
        yourpoint = +1

    elif usrinp == "scissors" and computer_choice == "rock":
        print(computer_choice)
        print("computer won the point")
        aipoint = +1

    elif usrinp == "rock" and computer_choice == "scissors":
        print(computer_choice)
        print("you won the point")
        yourpoint = +1

    elif usrinp == "rock" and computer_choice == "rock":
        print(computer_choice)
        print("its a tie")

    elif usrinp == "scissors" and computer_choice == "scissors":
        print(computer_choice)
        print("its a tie")

    elif usrinp == "paper" and computer_choice == "paper":
        print(computer_choice)
        print("its a tie")


    print("your points: ", yourpoint)
    print("computer's points: ", aipoint)

    if yourpoint > aipoint:
        minus = yourpoint - aipoint
        print("you won by: ", minus, "points!")

    else:
        cmin = yourpoint - aipoint
        print("you lost by: ", cmin, "points")

rps()


