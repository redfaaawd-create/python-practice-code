x = int(input())
y = int(input())

starting = min(x,y)
ending = max(x,y)

total = 0


for i in range(starting + 1, ending):
    if i % 2 != 0:
        total += i


    elif x %2==0 and y%2==0:
        print(0)


print(total)

