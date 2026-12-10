# Day 13 - Mini Project

students = []

while True:
    print("\n1. Add Student")
    print("2. Show All Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        try:
            marks = int(input("Enter marks: "))
            students.append({"name": name, "marks": marks})
            print("Student Added!")
        except ValueError:
            print("Please enter only numbers!")

    elif choice == "2":
        if len(students) == 0:
            print("No students yet!")
        else:
            for s in students:
                print(s["name"], "-", s["marks"])

    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Wrong choice!")