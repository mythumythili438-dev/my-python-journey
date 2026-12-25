# Day 28 - Library Management

books = ["Python Basics", "Java", "C Language", "Maths", "English"]
issued = []

while True:
    print("\n--- Mythili Library ---")
    print("1. View Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        print("\nAvailable Books:")
        for book in books:
            print("-", book)
        print("Issued Books:", issued)
        
    elif choice == "2":
        book = input("Book peru ivvu: ")
        if book in books:
            books.remove(book)
            issued.append(book)
            print(book, "issued ✅")
        else:
            print("Ee book ledu ❌")
            
    elif choice == "3":
        book = input("Return chese book peru: ")
        if book in issued:
            issued.remove(book)
            books.append(book)
            print(book, "returned ✅")
        else:
            print("Ee book nuvvu teesukoledu ❌")
            
    elif choice == "4":
        print("Bye Mythili!")
        break
    else:
        print("Wrong Choice")