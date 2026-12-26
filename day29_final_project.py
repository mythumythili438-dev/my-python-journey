# Day 29 - Final Project Part 1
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

def topper():
    if len(students) == 0:
        print("Students evaru leru")
    else:
        top = max(students, key=students.get)
        print("🏆 Topper:", top, "-", students[top], "marks")

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Topper")
    print("4. Exit")
    
    choice = input("Choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        topper()
    elif choice == "4":
        print("Bye Mythili!")
        break
    else:
        print("Wrong Choice")