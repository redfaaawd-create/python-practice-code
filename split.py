a = input()
b = a.split()
c1 = int(b[0])
u1 = int(b[1])
p1 = float(b[2])
total1 = u1 * p1

a1= input()
b1 = a1.split()
c2 = int(b1[0])
u2 = int(b1[1])
p2 = float(b1[2])
total2 = u2 * p2

total = total1+total2
print("VALOR A PAGAR: R$", f'{total:.2f}')



