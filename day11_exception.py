# Day 11 - Exception Handling - Try Except

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result is:", result)

except ZeroDivisionError:
    print("Error! Cannot divide by zero!")

except ValueError:
    print("Error! Please enter only numbers!")

except Exception as e:
    print("Something went wrong:", e)

print("Program finished without crashing!")