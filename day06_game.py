secret = 7

print("Guess the number 1 to 10")

guess = int(input("Nee guess enti? "))

while guess != secret:
    print("Wrong! Malli try chey")
    guess = int(input("Nee guess enti? "))

print("Correct! Nuvvu gelichav!")
