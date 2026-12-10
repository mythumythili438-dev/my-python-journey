# Day 12 - Dictionary

student = {
    "name": "Arun",
    "age": 20,
    "marks": 90
}

print("Name:", student["name"])
print("Marks:", student["marks"])

# Add new key
student["city"] = "Tirupati"
print(student)

# Loop
for key, value in student.items():
    print(key, ":", value)