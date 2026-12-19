# Day 21 - Student Management System

students = []

def add_student():
    name = input("Student Name: ")
    marks = int(input("Marks: "))
    students.append({"name": name, "marks": marks})
    print("Added Successfully!")

def show_students():
    if len(students) == 0:
        print("No students yet")
    else:
        for s in students:
            print(s["name"], "-", s["marks"])

def search_student():
    name = input("Search Name: ")
    for s in students:
        if s["name"] == name:
            print("Found:", s["name"], s["marks"])
            return
    print("Not Found")

while True:
    print("\n1. Add Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("Enter Choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Bye Mythili!")
        break
    else:
        print("Wrong Choice")