name = input()
unique_chars = set(name)

if len(unique_chars) % 2 == 1:
    print("IGNORE HIM!")
else:
    print("CHAT WITH HER!")