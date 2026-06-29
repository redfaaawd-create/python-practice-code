even_count = 0

for _ in range(5):
    num = int(input())
    if num % 2 == 0:
        even_count += 1

print(even_count, "valores pares")