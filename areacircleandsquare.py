pi = 3.14159
radius = float(input("Write the radius here: "))
circleA = pi * radius * radius
print(circleA)

squareA = (2*radius) ** 2
subtract = squareA - circleA
print("area of square is  ",f"{squareA:.2f}")
print("area of circle is  ",f"{circleA:.2f}")
print("Difference is ",f"{subtract:.2f}")
