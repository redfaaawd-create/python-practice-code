#Python program to print all the even numbers within the given range.
a = int(input("write here the range of the even number serial: "))

for i in range(1,a+1):
    if i%2  == 0:
        print(i)


