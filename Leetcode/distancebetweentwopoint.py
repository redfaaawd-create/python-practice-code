import math
xone,yone =map(float, input().split())
xtwo,ytwo =map(float, input().split())
distance = math.sqrt((xtwo-xone)**2 + (ytwo - yone)**2)
print(f"{distance:.4f}")