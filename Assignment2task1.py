a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = input("choose the arithmetic operation +, -, *, /, %, // :")

if c == "+":
    print("Answer:", a + b)
elif c == "-":
    print("Answer:", a - b)
elif c == "*":
    print("Answer:", a * b)
elif c == "/":
    if b != 0:
        print("Answer:", a / b)
    else:
        print("Cannot divide by zero")
elif c == "%":
    if b != 0:
        print("Answer:", a % b)
    else:
        print("Cannot divide by zero")
elif c == "//":
    print("Answer:", a // b)
else:
    print("Invalid Selection")