# Day 23 - Password Generator

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + "@#$%"
    password = ""
    for i in range(length):
        password = password + random.choice(characters)
    return password

print("--- Password Generator ---")
length = int(input("Password Length (example: 8, 12): "))

password = generate_password(length)
print("Your Password:", password)

# Save in file
with open("my_password.txt", "a") as f:
    f.write(password + "\n")
print("Saved in my_password.txt")