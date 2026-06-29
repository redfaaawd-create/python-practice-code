frnd,fenceheight = map(int, input().split())
sumv = 0
arr = list(map(int, input().split()))
for i in arr:

    if i <= fenceheight:
        sumv+=1

    else:
        sumv+=2


print(sumv)