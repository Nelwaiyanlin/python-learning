# Topic: List Comprehensions
# Objective: Learn concise and readable ways to create,
# transform, and filter collections in Python.


# Example 1: Traditional for loop
print("=== Example 1: Traditional For Loop ===")

numbers = []

for i in range(1, 11):
    numbers.append(i)

print(numbers)


# Example 2: Basic list comprehension
print("\n=== Example 2: Basic List Comprehension ===")

numbers = [i for i in range(1, 11)]

print(numbers)


# Example 3: Generate squares
print("\n=== Example 3: Squares ===")

squares = [i ** 2 for i in range(1, 11)]

print(squares)


# Example 4: Generate cubes
print("\n=== Example 4: Cubes ===")

cubes = [i ** 3 for i in range(1, 11)]

print(cubes)


# Example 5: Filter even numbers
print("\n=== Example 5: Even Numbers ===")

even_numbers = [i for i in range(1, 21) if i % 2 == 0]

print(even_numbers)


# Example 6: Filter odd numbers
print("\n=== Example 6: Odd Numbers ===")

odd_numbers = [i for i in range(1, 21) if i % 2 != 0]

print(odd_numbers)


# Example 7: Filter positive numbers
print("\n=== Example 7: Positive Numbers ===")

numbers = [-10, 5, -3, 8, 0, 12, -7, 20]

positive_numbers = [n for n in numbers if n > 0]

print(positive_numbers)


# Example 8: Convert strings to uppercase
print("\n=== Example 8: Uppercase Conversion ===")

languages = ["python", "javascript", "java", "html", "css"]

uppercase_languages = [language.upper() for language in languages]

print(uppercase_languages)


# Example 9: Convert strings to lowercase
print("\n=== Example 9: Lowercase Conversion ===")

names = ["WAI", "ALICE", "JOHN", "DAVID"]

lowercase_names = [name.lower() for name in names]

print(lowercase_names)


# Example 10: Calculate word lengths
print("\n=== Example 10: Word Lengths ===")

words = ["Python", "Programming", "Developer", "Engineer"]

lengths = [len(word) for word in words]

print(lengths)


# Example 11: Filter long words
print("\n=== Example 11: Long Words ===")

words = ["AI", "Python", "Web", "Developer", "Java", "Engineer"]

long_words = [word for word in words if len(word) >= 6]

print(long_words)


# Example 12: Conditional expressions
print("\n=== Example 12: Even or Odd ===")

results = [
    "Even" if number % 2 == 0 else "Odd"
    for number in range(1, 11)
]

print(results)


# Example 13: Pass or fail
print("\n=== Example 13: Pass or Fail ===")

scores = [85, 45, 72, 90, 58, 66, 40, 100]

results = [
    "Pass" if score >= 60 else "Fail"
    for score in scores
]

print(f"Scores: {scores}")
print(f"Results: {results}")


# Example 14: Filter passing scores
print("\n=== Example 14: Passing Scores ===")

scores = [85, 45, 72, 90, 58, 66, 40, 100]

passing_scores = [score for score in scores if score >= 60]
failing_scores = [score for score in scores if score < 60]

print(f"Passing scores: {passing_scores}")
print(f"Failing scores: {failing_scores}")
print(f"Passed: {len(passing_scores)}")
print(f"Failed: {len(failing_scores)}")


# Example 15: Multiple conditions
print("\n=== Example 15: Multiple Conditions ===")

numbers = [
    i for i in range(1, 101)
    if i % 3 == 0 and i % 5 == 0
]

print(numbers)


# Example 16: Convert Celsius to Fahrenheit
print("\n=== Example 16: Temperature Conversion ===")

celsius = [0, 10, 20, 25, 30, 35, 40]

fahrenheit = [(temp * 9 / 5) + 32 for temp in celsius]

print(f"Celsius: {celsius}")
print(f"Fahrenheit: {fahrenheit}")


# Example 17: Apply a discount
print("\n=== Example 17: Discount Calculator ===")

prices = [1000, 2500, 5000, 8000, 12000]

discounted_prices = [price * 90 // 100 for price in prices]

print(f"Original prices: {prices}")
print(f"Discounted prices: {discounted_prices}")


# Example 18: Remove whitespace
print("\n=== Example 18: Data Cleaning ===")

raw_names = [" Wai ", " Alice", "John ", " David "]

cleaned_names = [name.strip() for name in raw_names]

print(cleaned_names)


# Example 19: Remove empty strings
print("\n=== Example 19: Remove Empty Strings ===")

data = ["Python", "", "Java", "   ", "JavaScript", "Git"]

filtered_data = [item.strip() for item in data if item.strip()]

print(filtered_data)


# Example 20: Flatten a nested list
print("\n=== Example 20: Flatten a Matrix ===")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [value for row in matrix for value in row]

print(flattened)


# Example 21: Generate a multiplication table
print("\n=== Example 21: Multiplication Table ===")

table = [
    [i * j for j in range(1, 10)]
    for i in range(1, 10)
]

for row in table:
    print(row)


# Example 22: Generate coordinate pairs
print("\n=== Example 22: Coordinate Pairs ===")

coordinates = [
    (x, y)
    for x in range(3)
    for y in range(3)
]

print(coordinates)


# Example 23: Dictionary comprehension
print("\n=== Example 23: Dictionary Comprehension ===")

squares = {i: i ** 2 for i in range(1, 11)}

print(squares)


# Example 24: Set comprehension
print("\n=== Example 24: Set Comprehension ===")

numbers = [1, 2, 2, 3, 3, 4, 4, 5]

unique_squares = {n ** 2 for n in numbers}

print(sorted(unique_squares))


# Example 25: Student data filtering
print("\n=== Example 25: Student Data Filtering ===")

students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 58},
    {"name": "David", "score": 76},
    {"name": "Emma", "score": 95}
]

passing_students = [
    student["name"]
    for student in students
    if student["score"] >= 60
]

top_students = [
    student["name"]
    for student in students
    if student["score"] >= 90
]

print(f"Passing students: {passing_students}")
print(f"Top students: {top_students}")


# Example 26: TOEIC score analysis
print("\n=== Example 26: TOEIC Score Analysis ===")

# Sample test records
toeic_scores = [550, 630, 700, 750, 770]
target_score = 900

remaining_points = [
    max(0, target_score - score)
    for score in toeic_scores
]

print(f"Test scores: {toeic_scores}")
print(f"Remaining points: {remaining_points}")


# Example 27: Weekly study analysis
print("\n=== Example 27: Weekly Study Analysis ===")

study_hours = {
    "Monday": 2,
    "Tuesday": 1.5,
    "Wednesday": 3,
    "Thursday": 2.5,
    "Friday": 1,
    "Saturday": 4,
    "Sunday": 3
}

daily_goal = 2

achieved_days = [
    day for day, hours in study_hours.items()
    if hours >= daily_goal
]

remaining_days = [
    day for day, hours in study_hours.items()
    if hours < daily_goal
]

print(f"Goal achieved: {achieved_days}")
print(f"Goal not achieved: {remaining_days}")
print(f"Total successful days: {len(achieved_days)}")


# Example 28: Product filtering system
print("\n=== Example 28: Product Filtering System ===")

products = [
    {"name": "Laptop", "price": 120000, "stock": 5},
    {"name": "Mouse", "price": 3000, "stock": 10},
    {"name": "Keyboard", "price": 8000, "stock": 0},
    {"name": "Monitor", "price": 25000, "stock": 3},
    {"name": "Headphones", "price": 15000, "stock": 8}
]

budget = 20000

available_products = [
    product
    for product in products
    if product["price"] <= budget and product["stock"] > 0
]

print(f"Budget: {budget:,} yen")
print("\nAvailable products:")

for product in available_products:
    print(f"{product['name']}: {product['price']:,} yen")