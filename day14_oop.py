# Day 14 - Class and Object

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(f"Name: {self.name}, Marks: {self.marks}")
        if self.marks >= 35:
            print("Result: Pass")
        else:
            print("Result: Fail")

# Creating objects
s1 = Student("Arun", 90)
s2 = Student("Ravi", 30)

s1.show()
print("---")
s2.show()