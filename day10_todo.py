# Day 19 - ToDo App

tasks = []

while True:
    print("\n1. Add Task | 2. Show Tasks | 3. Exit")
    ch = input("Choice: ")
    if ch == "1":
        tasks.append(input("Enter task: "))
    elif ch == "2":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
    elif ch == "3":
        break
    else:
        print("Wrong choice")