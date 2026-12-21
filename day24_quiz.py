# Day 24 - Quiz App

questions = [
    {"q": "Python ni evaru create chesaru?", "a": "guido"},
    {"q": "2 + 3 * 2 = ?", "a": "8"},
    {"q": "India capital enti?", "a": "delhi"},
    {"q": "List ki symbol enti? [] or () ?", "a": "[]"},
    {"q": "AI full form lo A ante?", "a": "artificial"}
]

score = 0

print("--- Mythili Quiz App ---")

for item in questions:
    answer = input(item["q"] + " ")
    if answer.lower() == item["a"]:
        print("Correct! ✅")
        score = score + 1
    else:
        print("Wrong ❌ Correct answer:", item["a"])

print("\nYour Score:", score, "/", len(questions))

if score == 5:
    print("Excellent Mythili!")
elif score >= 3:
    print("Good Job!")
else:
    print("Practice chey, next time vastundhi")