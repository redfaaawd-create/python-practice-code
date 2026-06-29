apple = 20
banana = 10
mango = 30

askA = float(input("How many apples you want?: "))
askB = float(input("How many banana you want?: "))
askM = float(input("How many mangos you want?: "))
if askA <0:
    print("you cant give negative signs!!!")
    exit()

elif askB <0:
    print("you cant give negative signs!!!")
    exit()

elif askM < 0:
    print("you cant give negative signs!!!")
    exit()

resultA = askA*apple
resultB = askB*banana
resultM = askM*mango
total = resultA+resultB+resultM
print(total,"$")
