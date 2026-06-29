points = 0
print("MCQ GENERAL QUESTIONS.-------")

# 1
firsta = input("1. What is the capital city of Australia?\nA) Sydney, B) Melbourne, C) Canberra, D) Brisbane: ")
if firsta in ["C", "c", "Canberra"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 2
seca = input("\n2. Who wrote the play Romeo and Juliet?\nA) Charles Dickens, B) William Shakespeare, C) Jane Austen, D) Mark Twain: ")
if seca in ["B", "b", "William Shakespeare"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 3
thirda = input("\n3. What is the chemical symbol for Gold?\nA) Au, B) Ag, C) Gd, D) Go: ")
if thirda in ["A", "a", "Au"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 4
fourtha = input("\n4. Which planet is known as the Red Planet?\nA) Venus, B) Mars, C) Jupiter, D) Mercury: ")
if fourtha in ["B", "b", "Mars"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 5
fiftha = input("\n5. How many continents are there on Earth?\nA) 5, B) 6, C) 7, D) 8: ")
if fiftha in ["C", "c", "7"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 6
sixtha = input("\n6. Who is the current Secretary-General of the United Nations (as of 2025)?\nA) António Guterres, B) Ban Ki-moon, C) Kofi Annan, D) Javier Pérez de Cuéllar: ")
if sixtha in ["A", "a", "António Guterres"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 7
seventha = input("\n7. Which gas do plants absorb from the atmosphere?\nA) Oxygen, B) Nitrogen, C) Carbon Dioxide, D) Hydrogen: ")
if seventha in ["C", "c", "Carbon Dioxide", "carbondioxide", "carbon dioxide"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 8
eightha = input("\n8. What is the largest organ in the human body?\nA) Brain, B) Heart, C) Skin, D) Liver: ")
if eightha in ["C", "c", "Skin", "skin"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 9
ninetha = input("\n9. In which year did World War II end?\nA) 1940, B) 1942, C) 1945, D) 1950: ")
if ninetha in ["C", "c", "1945"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# 10
tentha = input("\n10. What is the boiling point of water at sea level in Celsius?\nA) 90°C, B) 95°C, C) 100°C, D) 110°C: ")
if tentha in ["C", "c", "100", "100°C", "100 degree celsius"]:
    points += 1
    print("You are correct!")
else:
    print("Wrong!")
    points -= 1

# Final score
print("\nTOTAL POINTS =", points)