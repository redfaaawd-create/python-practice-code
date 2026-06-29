inp = float(input())
if inp > 25 and inp< 50:
    print("Intervalo (25,50]\n")
elif inp<=25 and inp >0:
    print("Intervalo [0,25]\n")
elif inp>50 and inp<75:
    print("Intervalo (50,75]\n")
elif inp>75:
    print("Intervalo (75,100]\n")
if inp<0:
    print("Fora de intervalo\n")
if inp>100:
    print("Fora de intervalo\n")