numoftime = int(input())
count = 0
for i in range(numoftime):
    string = input()
    if string[1]=='+':
        count = count+1

    else:
        count = count-1

print(count)








