positive_count = 0
positive_sum = 0


for i in range(6):
    number = float(input())
    if number > 0:
        positive_count += 1
        positive_sum += number


average = positive_sum / positive_count


print(f"{positive_count} valores positivos")
print(f"{average:.1f}")