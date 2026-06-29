a = []
maximumnum = ""
for i in range(1,101):
    num = int(input())
    a.append(num)
    maximumnum = max(a)



print(maximumnum)
print(a.index(maximumnum)+1)