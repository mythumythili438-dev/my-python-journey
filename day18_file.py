# Day 18 - File Handling

name = input("Enter name: ")
marks = input("Enter marks: ")

with open("students.txt", "a") as f:
    f.write(f"{name} - {marks}\n")

print("Saved!")

with open("students.txt", "r") as f:
    print(f.read())