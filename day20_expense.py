# Day 20 - Expense Tracker

expenses = []

while True:
    print("\n1. Add Expense | 2. Show Total | 3. Exit")
    ch = input("Choice: ")
    if ch == "1":
        item = input("Item: ")
        amount = int(input("Amount: "))
        expenses.append((item, amount))
    elif ch == "2":
        total = sum(a for _, a in expenses)
        print("Total:", total)
        for item, amt in expenses:
            print(item, "-", amt)
    elif ch == "3":
        print("Bye!")
        break