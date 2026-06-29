amount = float(input())
whole_part = amount

# Notes
takawith100 = whole_part / 100
remaining_after_100 = whole_part % 100
takawith50 = remaining_after_100 / 50
remaining_after_50 = remaining_after_100 % 50
takawith20 = remaining_after_50 / 20
remaining_after_20 = remaining_after_50 % 20
takawith10 = remaining_after_20 / 10
remaining_after_10 = remaining_after_20 % 10
takawith5 = remaining_after_10 / 5
remaining_after_5 = remaining_after_10 % 5
takawith2 = remaining_after_5 / 2
remaining_after_2 = remaining_after_5 % 2

# Coins
coins_total = amount * 100
coin_remainder = int(coins_total) % 100
coinwith50 = coin_remainder / 50
remaining_after_coin50 = coin_remainder % 50
coinwith25 = remaining_after_coin50 / 25
remaining_after_coin25 = remaining_after_coin50 % 25
coinwith10 = remaining_after_coin25 / 10
remaining_after_coin10 = remaining_after_coin25 % 10
coinwith5 = remaining_after_coin10 / 5
coinwith1 = remaining_after_coin10 % 5

print("NOTAS:")
print("{} nota(s) de R$ 100.00".format(int(takawith100)))
print("{} nota(s) de R$ 50.00".format(int(takawith50)))
print("{} nota(s) de R$ 20.00".format(int(takawith20)))
print("{} nota(s) de R$ 10.00".format(int(takawith10)))
print("{} nota(s) de R$ 5.00".format(int(takawith5)))
print("{} nota(s) de R$ 2.00".format(int(takawith2)))

print("MOEDAS:")
print("{} moeda(s) de R$ 1.00".format(int(remaining_after_2)))
print("{} moeda(s) de R$ 0.50".format(int(coinwith50)))
print("{} moeda(s) de R$ 0.25".format(int(coinwith25)))
print("{} moeda(s) de R$ 0.10".format(int(coinwith10)))
print("{} moeda(s) de R$ 0.05".format(int(coinwith5)))
print("{} moeda(s) de R$ 0.01".format(int(coinwith1)))
