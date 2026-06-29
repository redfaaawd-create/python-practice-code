def calculate():
    ans = None
    numinp = int(input("Write the number of numbers: "))
    operatorinp = input("Write the operator (+, -, *, /): ")

    if operatorinp not in ["+", "-", "*", "/"]:
        print("Invalid operator. Please enter one of +, -, *, or /.")
        return

    for _ in range(numinp):
        num = int(input("Enter a number: "))

        if ans is None:
            ans = num  # Initialize ans with the first number
        else:
            if operatorinp == "+":
                ans += num
            elif operatorinp == "-":
                ans -= num
            elif operatorinp == "*":
                ans *= num
            elif operatorinp == "/":
                if num == 0:
                    print("Error: Division by zero is not allowed.")
                    return
                ans /= num

    print("Your answer is:", ans)

# Call the function
calculate()


