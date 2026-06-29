numinp = int(input())
for x in range(numinp):
    num = int(input())
    if num % 2==0 and num <0:
        print("EVEN NEGATIVE")
    elif num % 2==0 and num >0:
        print("EVEN POSITIVE")
    elif num % 2==1 and num<0:
        print("ODD NEGATIVE")
    elif num % 2==1 and num>0:
        print("ODD POSITIVE")
    elif num == 0:
        print("NULL")





