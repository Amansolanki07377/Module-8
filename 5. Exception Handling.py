#Write a Python program to handle exceptions in a simple calculator (division by zero, invalid 
#input).


try:
  
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        try:
            result = num1 / num2
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed!")
            result = None
    else:
        print("Invalid operator!")
        result = None

    if result is not None:
        print(f"Result: {num1} {operator} {num2} = {result}")

except ValueError:
    print("Error: Please enter valid numeric values!")
