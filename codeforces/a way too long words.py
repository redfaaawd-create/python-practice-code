# step1: take the range input from user
# take the input based on the rangeinput
# step3: check input if the word has more than 10 charcaters then
# take the first letter and the last letter and have to take the middle letters as numbers.
#
# step4:and if the number is inside 10 characters then just print
# the same word

rangeint = int(input())

for i in range(rangeint):
    wordint = input()

    if len(wordint) >10:
        print(f"{wordint[0]}{len(wordint)-2}{wordint[-1]}")

    else:
        print(wordint)
