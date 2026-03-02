# Basic list comprehension
squares = [x**2 for x in range(10)]
print(squares) 
# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares) 
# With if-else
labels = ['even' if x % 2 == 0 else 'odd' for x in range(5)]
print(labels) 
# Nested list comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(matrix) 
# Flatten nested list
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in nested for num in row]
print(flat)
# Multiple conditions
numbers = [x for x in range(100) if x % 2 == 0 if x % 5 == 0]
print(numbers) 
# String operations
words = ['hello', 'world', 'python']
upper_words = [word.upper() for word in words]
print(upper_words) 
# Complex transformation
people = [
{'name': 'Alice', 'age': 25},
{'name': 'Bob', 'age': 30},
{'name': 'Charlie', 'age': 35}
]
names = [person['name'] for person in people if person['age'] >= 30]
print(names) 