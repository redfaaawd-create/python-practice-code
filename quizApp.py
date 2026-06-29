count = 0
print("1. What keeps the doctor away?\n a) Apple\n b) Mango \n c) watermelon ")
answer1 = input(" write here the answer: ")
if answer1 == "b" or answer1 == "c":
    print("invalid input!")
    answer1 = input(" write here the answer: ")
print("Who is the king of jungle? \n a) Tiger \n b) deer \n c) Lion")
answer2 = input(" write here the answer: ")
if answer2 == "a" or answer2 == "b":
    print("invalid input!")
    answer2 = input(" write here the answer: ")
print("who is the smartest person in the world \n a) isaac Newton \n b) Albert Einstien \n c) Thomas")
answer3 = input(" write here the answer: ")
if  answer3 == "a" or answer3 == "c":
    print("invalid input!")
    answer3 = input(" write here the answer: ")
if answer1 == "a":
     count = count+1

if answer2 == "c":
    count = count+1

if answer3 == "b":
    count = count+1
print("Your point is: ", count)


