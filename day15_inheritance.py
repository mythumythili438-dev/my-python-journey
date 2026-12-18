# Day 15 - Inheritance

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

    def show(self):
        print(self.name, "-", self.marks)

s1 = Student("Arun", 95)
s1.show()