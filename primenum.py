def primenum(numinput):
    if numinput<=1:
        return False

    for i in range(2,numinput):
        if numinput % i == 0:
            return False
    return True

def main():
    #a = 0
    numinput = int(input())
    #a = numinput //2


    print(primenum(numinput))

if __name__ == "__main__":
    main()