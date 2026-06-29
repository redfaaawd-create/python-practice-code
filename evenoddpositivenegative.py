even_count = 0
odd_count = 0
positive_count = 0
negative_count = 0

for i in range(5):
    inp = int(input())

    if inp % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

    if inp > 0:
        positive_count += 1
    elif inp < 0:
        negative_count += 1

print(even_count, "valor(es) par(es)")
print(odd_count, "valor(es) impar(es)")
print(positive_count, "valor(es) positivo(s)")
print(negative_count, "valor(es) negativo(s)")