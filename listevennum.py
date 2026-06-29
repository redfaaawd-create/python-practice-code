#Write a Python function that takes a list of numbers and returns a new list with only the even numbers.

numinp = list(map(int, input().split()))
finallist= []
for i in range(len(numinp)):
    if numinp[i] %2==0:
        finallist.append(numinp[i])

print(finallist)