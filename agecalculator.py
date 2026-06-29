strtm,strty,endm,endy = map(int,input().split())
if endm > strtm:
    m = endm - strtm
    y = endy - strty
    print(f"your age is {y} year and {m} month")

elif strtm > endm:
    m = endm + 12 -strtm
    y = endy - strty -1
    print(f"your age is {y} year and {m} month")

elif strtm == endm and endy > strty:
    y = endy - strty
    print(f"your age is {y} year and 0 month")

