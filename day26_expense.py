# Day 26 - Expense Tracker

expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        name = input("Expense Name (Food/Bus/Book): ")
        amount = int(input("Amount: "))
        expenses.append({"name": name, "amount": amount})
        
        with open("expenses.txt", "a") as f:
            f.write(name + " - " + str(amount) + "\n")
        print("Added ✅")
        
    elif choice == "2":
        print("\nYour Expenses:")
        for e in expenses:
            print(e["name"], "-", e["amount"])
            
    elif choice == "3":
        total = 0
        for e in expenses:
            total = total + e["amount"]
        print("Total Karchu:", total)
        
    elif choice == "4":
        print("Bye Mythili!")
        break
    else:
        print("Wrong Choice")