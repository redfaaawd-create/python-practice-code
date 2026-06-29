def primenumber(primeinput):
    prime = False
    j=0
    if primeinput<=1:
        return prime
    else:
        for i in range(2, primeinput):
            if primeinput % i == 0:
                return prime
                j = 1
            break
    if j == 0:
        return True
is_prime=primenumber(5)


if is_prime:
    print(" prime")

else:
    print("Not prime")






