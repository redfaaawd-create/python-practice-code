#a = [1,2,3,4,5,6,7,8,9,10]

#for i in range(len(a)):
    #if a[i]%2==0:
       # print(a[i])


#even = list(filter(lambda x: x%2==0,a))
#print(even)





#nums = [-5, -1, 0, 3, 7, -2]

#positive = list(filter(lambda a: a>=0,nums))

#print(positive)


#words = ['cat', 'elephant', 'dog', 'tiger']



#long_words = list(filter(lambda word: len(word) > 4, words))

#print(long_words)



numbers = [1, 2, 3, 4, 5, 6]

def square(x):
    return x*x


def is_even(x):
    return x % 2 == 0


squared_numbers = list(map(square, numbers))


even_numbers = list(filter(square, numbers))

print("Squared:", squared_numbers)
print("Even numbers:", even_numbers)