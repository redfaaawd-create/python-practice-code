n = int(input())
numbers = []

for _ in range(n):
    num = int(input())
    numbers.append(num)

even = sorted([x for x in numbers if x % 2 == 0])
odd = sorted([x for x in numbers if x % 2 != 0], reverse=True)

for num in even + odd:
    print(num)