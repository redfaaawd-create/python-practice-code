inp = int(input())
for i in range(1,inp+1):
    a = int(input())

    divisble = []
    for j in range(1,a+1):
        if a%j==0:
            divisble.append(j)

    print(f"case{i}:", ' '.join(map(str,divisble)))


#np = int(input())
#for i in range(1, inp + 1):
   # a = int(input())
  #  divisors = []
   # for j in range(1, a + 1):
        #if a % j == 0:
            #divisors.append(j)
   # print(f"Case {i}:", ' '.join(map(str, divisors)))

