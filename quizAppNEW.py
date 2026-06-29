score = 0
name = input("Write your name here: ")
def quiz(score):


    questionone = int(input("What is 4+4: "))

    if questionone == 8:
        print("Yes your answer is correct!")
        score = score + 1

    else:
        print("Your answer is not correct...")
        score = score - 0.5

    questiontwo = input("What is the smallest bone in the human body?: ")

    if questiontwo == "Stapes":
        print("Yes you got the answer right!")
        score = score + 1

    else:
        print("sorry your answer is wrong..")
        score = score - 0.5

    p = "python"
    j = "java"
    questiontheree = input(
        "(MUST BE WRITTEN IN LOWERCASE!) Which of them are programing language: Python,HTML,Java,CSS: ")

    if p and j in questiontheree:
        print("Your answer is corrrect")
        score = score + 1

    else:
        print("Your answer is wrong")
        score = score - 0.5
    print("Your Quiz is finished...")
    answer(score)

def answer(score):
    if score <= 0:
        print("0/3")
    else:
        print("You got", score, "/", "3")


quiz(0)


