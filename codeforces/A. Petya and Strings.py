# step1; take 2 inputs from user
# step2: compare the 2 inputs from user
# step3: If the first string is less than the second one, print "-1".
#If the second string is less than the first one, print "1
#If the strings are equal, print "0"
strint1 = input().lower()
strint2 = input().lower()

if strint1 >strint2:
    print("1")

elif strint1<strint2:
    print("-1")

elif strint1 == strint2:
    print("0")
