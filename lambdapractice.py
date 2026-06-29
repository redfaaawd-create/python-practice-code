# Filter all numbers greater than 50 from a list using lambda.
# Input: [10, 55, 32, 67, 89, 20] → Output: [55, 67, 89]
# for i in range(len(a)):
#     if a[i] > 50:
#         print(a[i])
a = [10, 55, 32, 67, 89, 20]

greaterfifty = filter(lambda a: a > 50,a)

for i in greaterfifty:
    print(i)