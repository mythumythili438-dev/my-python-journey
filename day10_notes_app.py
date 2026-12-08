# Day 10 - Notes App - File Handling

while True:
    print("\n--- NOTES APP ---")
    print("1. Note Add chey")
    print("2. Notes Chudu")
    print("3. Exit")
    
    choice = input("Nee choice enti? (1/2/3): ")

    if choice == "1":
        note = input("Note raayi: ")
        # 'a' ante append - old notes povu
        with open("notes.txt", "a") as file:
            file.write(note + "\n")
        print("Note save ayyindhi!")

    elif choice == "2":
        try:
            with open("notes.txt", "r") as file:
                data = file.read()
                print("\n--- Nee Notes ---")
                print(data)
        except FileNotFoundError:
            print("Inka notes levu! Mundhu oka note add chey.")

    elif choice == "3":
        print("Bye! Notes save ayyayi.")
        break

    else:
        print("Wrong choice! 1, 2, 3 lo okati ivvu.")