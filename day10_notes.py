# Day 10 - Notes App - File Handling

while True:
    print("\n--- NOTES APP ---")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Exit")
    
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        note = input("Write your note: ")
        # 'a' means append - old notes will not be deleted
        with open("notes.txt", "a") as file:
            file.write(note + "\n")
        print("Note saved successfully!")

    elif choice == "2":
        try:
            with open("notes.txt", "r") as file:
                data = file.read()
                print("\n--- Your Notes ---")
                print(data)
        except FileNotFoundError:
            print("No notes yet! Please add a note first.")

    elif choice == "3":
        print("Bye! Your notes are saved.")
        break

    else:
        print("Wrong choice! Please enter 1, 2 or 3.")