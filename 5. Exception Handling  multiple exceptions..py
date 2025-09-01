# Write a Python program to demonstrate handling multiple exceptions.


    # Taking input
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Division operation
    result = num1 / num2

    # Accessing a list element (may cause IndexError)
    my_list = [10, 20, 30]
    index = int(input("Enter an index to access (0-2): "))
    value = my_list[index]

    print(f"Result of division: {result}")
    print(f"Value at index {index}: {value}")

# Handling multiple exceptions
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")

except ValueError:
    print("Error: Invalid input! Please enter numbers only.")

except IndexError:
    print("Error: Index out of range! Choose a valid index (0-2).")

except Exception as e:
    print("Some unexpected error occurred:", e)
