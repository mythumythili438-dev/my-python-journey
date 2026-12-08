a = int(input("First number: "))
b = int(input("Second number: "))
op = input("Enter + - * / : ")

if op == "+":
    print("Answer:", a + b)
elif op == "-":
    print("Answer:", a - b)
elif op == "*":
    print("Answer:", a * b)
elif op == "/":
    print("Answer:", a / b)
else:
    print("Wrong Symbol!")
