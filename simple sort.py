inp1,inp2,inp3=map(int, input().split())
lowest = inp1
if inp2 < lowest:
    lowest = inp2
if inp3 < lowest:
    lowest = inp3
highest = inp1
if inp2 > highest:
    highest = inp2
if inp3 > highest:
    highest = inp3
middle = inp1 + inp2 + inp3 - lowest - highest
print(lowest)
print(middle)
print(highest)
print("")
print(inp1)
print(inp2)
print(inp3)
