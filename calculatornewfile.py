answer = 0
numoftimes = int(input())
operator = input("+,-,*,/: ")
for i in range(numoftimes):
    numint = int(input())
    if operator == "+":
        answer = answer + numint


    elif operator == "-":
        answer = answer + numint


    elif operator == "*":
     answer= answer + numint


    elif operator == "/":
        answer = answer + numint




print(answer)

