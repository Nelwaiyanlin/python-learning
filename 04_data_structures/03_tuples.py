# Topic: Tuples
# Objective: Understand tuple creation, indexing, slicing,
# unpacking, immutability, and practical applications.


# Example 1: Create a tuple
print("=== Example 1: Create a Tuple ===")

languages = ("Python", "JavaScript", "Java", "C++")

print(languages)
print(type(languages))


# Example 2: Different data types
print("\n=== Example 2: Different Data Types ===")

numbers = (10, 20, 30, 40, 50)
fruits = ("Apple", "Banana", "Orange")
mixed_data = ("Wai Yan", 24, 168.0, True)
empty_tuple = ()

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed data: {mixed_data}")
print(f"Empty tuple: {empty_tuple}")


# Example 3: Single-element tuple
print("\n=== Example 3: Single-Element Tuple ===")

single_tuple = (100,)
single_value = (100)

print(single_tuple)
print(type(single_tuple))

print(single_value)
print(type(single_value))


# Example 4: Positive indexing
print("\n=== Example 4: Positive Indexing ===")

languages = ("Python", "JavaScript", "Java", "C++", "Go")

print(f"First element: {languages[0]}")
print(f"Second element: {languages[1]}")
print(f"Third element: {languages[2]}")


# Example 5: Negative indexing
print("\n=== Example 5: Negative Indexing ===")

print(f"Last element: {languages[-1]}")
print(f"Second last element: {languages[-2]}")


# Example 6: Tuple slicing
print("\n=== Example 6: Tuple Slicing ===")

numbers = (10, 20, 30, 40, 50, 60, 70, 80)

print(f"Original tuple: {numbers}")
print(f"First three elements: {numbers[:3]}")
print(f"Last three elements: {numbers[-3:]}")
print(f"Every second element: {numbers[::2]}")
print(f"Reversed tuple: {numbers[::-1]}")


# Example 7: Tuple immutability
print("\n=== Example 7: Tuple Immutability ===")

numbers = (10, 20, 30)

print(f"Original tuple: {numbers}")

# The following statement would raise a TypeError.
# numbers[0] = 100

print("Tuple elements cannot be reassigned.")


# Example 8: Tuple concatenation
print("\n=== Example 8: Tuple Concatenation ===")

frontend = ("HTML", "CSS", "JavaScript")
backend = ("Python", "Java", "Go")

technologies = frontend + backend

print(f"All technologies: {technologies}")


# Example 9: Tuple repetition
print("\n=== Example 9: Tuple Repetition ===")

numbers = (1, 2, 3)

repeated_tuple = numbers * 3

print(repeated_tuple)


# Example 10: Tuple methods
print("\n=== Example 10: Tuple Methods ===")

numbers = (10, 20, 30, 20, 40, 20, 50)

print(f"Count of 20: {numbers.count(20)}")
print(f"Index of 30: {numbers.index(30)}")


# Example 11: Tuple packing
print("\n=== Example 11: Tuple Packing ===")

student = "Wai Yan", 24, "Myanmar"

print(student)
print(type(student))


# Example 12: Tuple unpacking
print("\n=== Example 12: Tuple Unpacking ===")

student = ("Wai Yan", 24, "Myanmar")

name, age, country = student

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")


# Example 13: Extended unpacking
print("\n=== Example 13: Extended Unpacking ===")

numbers = (10, 20, 30, 40, 50, 60)

first, *middle, last = numbers

print(f"First: {first}")
print(f"Middle: {middle}")
print(f"Last: {last}")


# Example 14: Swap two variables
print("\n=== Example 14: Swap Variables ===")

a = 10
b = 20

print(f"Before: a = {a}, b = {b}")

a, b = b, a

print(f"After: a = {a}, b = {b}")


# Example 15: Iterate over a tuple
print("\n=== Example 15: Tuple Iteration ===")

countries = ("Myanmar", "Japan", "Thailand", "Singapore")

for index, country in enumerate(countries, start=1):
    print(f"{index}. {country}")


# Example 16: Membership operators
print("\n=== Example 16: Membership Operators ===")

languages = ("Python", "Java", "JavaScript")

print(f"Python available: {'Python' in languages}")
print(f"Rust available: {'Rust' in languages}")
print(f"C++ not available: {'C++' not in languages}")


# Example 17: Convert between lists and tuples
print("\n=== Example 17: List and Tuple Conversion ===")

original_tuple = (10, 20, 30)

temporary_list = list(original_tuple)
temporary_list.append(40)

updated_tuple = tuple(temporary_list)

print(f"Original tuple: {original_tuple}")
print(f"Updated tuple: {updated_tuple}")


# Example 18: Numerical operations
print("\n=== Example 18: Numerical Operations ===")

scores = (85, 92, 78, 88, 95)

print(f"Total: {sum(scores)}")
print(f"Average: {sum(scores) / len(scores):.2f}")
print(f"Highest score: {max(scores)}")
print(f"Lowest score: {min(scores)}")


# Example 19: Coordinates
print("\n=== Example 19: Coordinates ===")

point_a = (2, 3)
point_b = (5, 7)

x1, y1 = point_a
x2, y2 = point_b

distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

print(f"Point A: {point_a}")
print(f"Point B: {point_b}")
print(f"Distance: {distance:.2f}")


# Example 20: RGB colors
print("\n=== Example 20: RGB Colors ===")

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
white = (255, 255, 255)
black = (0, 0, 0)

print(f"Red: {red}")
print(f"Green: {green}")
print(f"Blue: {blue}")
print(f"White: {white}")
print(f"Black: {black}")


# Example 21: Nested tuples
print("\n=== Example 21: Nested Tuples ===")

students = (
    ("Wai", 85),
    ("Alice", 92),
    ("John", 78),
    ("David", 88),
    ("Emma", 95)
)

for name, score in students:
    status = "Pass" if score >= 60 else "Fail"

    print(f"{name}: {score} - {status}")


# Example 22: TOEIC score analysis
print("\n=== Example 22: TOEIC Score Analysis ===")

toeic_scores = (
    ("Listening", 430, 470),
    ("Reading", 340, 430)
)

current_total = 0
target_total = 0

for section, current, target in toeic_scores:
    remaining = max(0, target - current)

    current_total += current
    target_total += target

    print(f"\nSection: {section}")
    print(f"Current score: {current}")
    print(f"Target score: {target}")
    print(f"Remaining points: {remaining}")

print(f"\nCurrent total: {current_total}")
print(f"Target total: {target_total}")
print(f"Points needed: {max(0, target_total - current_total)}")