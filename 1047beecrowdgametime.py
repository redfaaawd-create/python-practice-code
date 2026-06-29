h1,m1,h2,m2 = map(int,input().split())
diff = ((h2 *60)+m2)-((h1 *60)+m1)
if diff <=0:
    diff += 24*60

hour = diff // 60
minute = diff % 60

print(f"O JOGO DUROU {hour} HORA(S) E {minute} MINUTO(S)")



