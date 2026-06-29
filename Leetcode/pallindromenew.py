
def pallindrome():
    n = int(input())
    rev = 0
    original = n

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if rev == original:
        print("True")
    else:
        print("False")



pallindrome()






