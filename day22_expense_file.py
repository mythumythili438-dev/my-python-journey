# Day 22 - Expense Tracker with File

def add_expense():
    item = input("Item Name: ")
    amount = int(input("Amount: "))
    
    with open("expenses.txt", "a") as f:
        f.write(f"{item} - {amount}\n")
    print("Saved!")

def show_expenses():
    total = 0
    try:
        with open("expenses.txt", "r") as f:
            for line in f:
                print(line.strip())
                amount = int(line.strip().split("-")[1])
                total = total + amount
        print("Total Expense:", total)
    except:
        print("No expenses yet")

while True:
    print("\n1. Add Expense")
    print("2. Show Expenses")
    print("3. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Wrong Choice")