# Day 25 - ATM Machine

balance = 10000
pin = "1234"

print("--- Mythili ATM ---")
user_pin = input("Enter PIN: ")

if user_pin != pin:
    print("Wrong PIN ❌")
else:
    print("Welcome Mythili ✅")
    while True:
        print("\n1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        
        choice = input("Choice: ")
        
        if choice == "1":
            print("Your Balance:", balance)
        elif choice == "2":
            amount = int(input("Deposit Amount: "))
            balance = balance + amount
            print("Deposited! New Balance:", balance)
        elif choice == "3":
            amount = int(input("Withdraw Amount: "))
            if amount > balance:
                print("Insufficient Balance ❌")
            else:
                balance = balance - amount
                print("Please take cash. Balance:", balance)
        elif choice == "4":
            print("Thank You! Bye")
            break
        else:
            print("Wrong Choice")