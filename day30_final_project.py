# Day 30 - Final Project Complete
# Student Management System

students = {}

def add_student():
    name = input("Student peru: ")
    marks = int(input("Marks: "))
    students[name] = marks
    print(name, "added ✅")

def view_students():
    if len(students) == 0:
        print("Students evaru leru")
    else:
        for name, marks in students.items():
            print(name, "-", marks, "marks")

def search_student():
    name = input("Search chese peru: ")
    if name in students:
        print(name, "-", students[name], "marks ✅")
    else:
        print("Student ledu ❌")

def delete_student():
    name = input("Delete chese peru: ")
    if name in students:
        del students[name]
        print(name, "deleted ✅")
    else:
        print("Student ledu ❌")

def topper():
    if len(students) == 0:
        print("Students evaru leru")
    else:
        top = max(students, key=students.get)
        print("🏆 Topper:", top, "-", students[top], "marks")

def save_file():
    with open("students.txt", "w") as file:
        for name, marks in students.items():
            file.write(name + " - " + str(marks) + "\n")
    print("File lo save ayyindhi ✅")

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Topper")
    print("6. Save to File")
    print("7. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        topper()
    elif choice == "6":
        save_file()
    elif choice == "7":
        print("🏆 30 Days Python Completed! Bye Mythili!")
        break
    else:
        print("Wrong Choice")