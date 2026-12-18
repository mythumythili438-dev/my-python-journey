# Day 16 - List Comprehension

numbers = [1, 2, 3, 4, 5]
squares = [x*x for x in numbers]
print(squares)

# Even numbers only
evens = [x for x in numbers if x % 2 == 0]
print(evens)