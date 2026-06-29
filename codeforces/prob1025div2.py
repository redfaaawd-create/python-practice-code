t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    too_many_winner = False
    if sum(a) > n-1 :
        too_many_winner = True
    liar = False
    for i in range(n-1):
        if a[i] == 0 and a[i+1]==0:
            liar = True


    if too_many_winner == True or liar == True:
        print("yes")

    else:
        print("no")
