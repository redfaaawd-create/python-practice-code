import random
attempt = 0

aiguess = random.randint(1,50)
while True:

    guess = int(input("Write here your guessing number between 1-50: "))
    attempt = attempt+1
    if guess < aiguess:
        print("Too low try again!")



    elif guess > aiguess:
        print("Too high try again!!")


    elif guess == aiguess:
        print("you are correct")
        print(attempt)
        exit()




