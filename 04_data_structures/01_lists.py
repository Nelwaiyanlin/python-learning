# Topic: Lists
# Objective: Understand list creation, indexing, slicing,
# modification, and basic list operations in Python.


# Example 1: Create a list
print("=== Example 1: Create a List ===")

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

print(languages)
print(type(languages))


# Example 2: Different data types
print("\n=== Example 2: Different Data Types ===")

numbers = [10, 20, 30, 40, 50]
fruits = ["Apple", "Banana", "Orange"]
mixed_data = ["Wai Yan", 24, 168.0, True]
empty_list = []

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed data: {mixed_data}")
print(f"Empty list: {empty_list}")


# Example 3: Positive indexing
print("\n=== Example 3: Positive Indexing ===")

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

print(f"First element: {languages[0]}")
print(f"Second element: {languages[1]}")
print(f"Third element: {languages[2]}")


# Example 4: Negative indexing
print("\n=== Example 4: Negative Indexing ===")

print(f"Last element: {languages[-1]}")
print(f"Second last element: {languages[-2]}")
print(f"Third last element: {languages[-3]}")


# Example 5: List slicing
print("\n=== Example 5: List Slicing ===")

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(f"Original list: {numbers}")
print(f"First three elements: {numbers[:3]}")
print(f"Last three elements: {numbers[-3:]}")
print(f"Index 2 to 5: {numbers[2:6]}")
print(f"Every second element: {numbers[::2]}")
print(f"Reversed list: {numbers[::-1]}")


# Example 6: Modify list elements
print("\n=== Example 6: Modify Elements ===")

fruits = ["Apple", "Banana", "Orange"]

print(f"Before: {fruits}")

fruits[1] = "Mango"

print(f"After: {fruits}")


# Example 7: Modify multiple elements
print("\n=== Example 7: Modify Multiple Elements ===")

numbers = [10, 20, 30, 40, 50]

print(f"Before: {numbers}")

numbers[1:4] = [200, 300, 400]

print(f"After: {numbers}")


# Example 8: List length
print("\n=== Example 8: List Length ===")

subjects = ["Python", "Mathematics", "English", "Physics"]

print(f"Subjects: {subjects}")
print(f"Number of subjects: {len(subjects)}")


# Example 9: List concatenation
print("\n=== Example 9: List Concatenation ===")

frontend = ["HTML", "CSS", "JavaScript"]
backend = ["Python", "Java", "Go"]

technologies = frontend + backend

print(f"Frontend: {frontend}")
print(f"Backend: {backend}")
print(f"All technologies: {technologies}")


# Example 10: List repetition
print("\n=== Example 10: List Repetition ===")

numbers = [1, 2, 3]
repeated_numbers = numbers * 3

print(f"Original list: {numbers}")
print(f"Repeated list: {repeated_numbers}")


# Example 11: Membership operators
print("\n=== Example 11: Membership Operators ===")

languages = ["Python", "JavaScript", "Java"]

print(f"Python available: {'Python' in languages}")
print(f"Rust available: {'Rust' in languages}")
print(f"C++ not available: {'C++' not in languages}")


# Example 12: Iterate over a list
print("\n=== Example 12: List Iteration ===")

countries = ["Myanmar", "Japan", "Thailand", "Singapore"]

for country in countries:
    print(country)


# Example 13: Enumerate list elements
print("\n=== Example 13: Enumerate Elements ===")

goals = [
    "Improve Python skills",
    "Achieve a TOEIC score of 900",
    "Learn web development",
    "Build personal projects",
    "Become a software engineer"
]

for index, goal in enumerate(goals, start=1):
    print(f"{index}. {goal}")


# Example 14: Numerical list operations
print("\n=== Example 14: Numerical Operations ===")

scores = [85, 92, 78, 88, 95]

total = sum(scores)
average = total / len(scores)
highest = max(scores)
lowest = min(scores)

print(f"Scores: {scores}")
print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Highest score: {highest}")
print(f"Lowest score: {lowest}")


# Example 15: Copy a list
print("\n=== Example 15: Copy a List ===")

original = [10, 20, 30]
copied = original.copy()

copied[0] = 100

print(f"Original list: {original}")
print(f"Copied list: {copied}")


# Example 16: List reference
print("\n=== Example 16: List Reference ===")

original = [10, 20, 30]
reference = original

reference[0] = 100

print(f"Original list: {original}")
print(f"Referenced list: {reference}")


# Example 17: Convert other objects to lists
print("\n=== Example 17: List Conversion ===")

word = "Python"
numbers = range(1, 11)

print(f"String to list: {list(word)}")
print(f"Range to list: {list(numbers)}")


# Example 18: Weekly study tracker
print("\n=== Example 18: Weekly Study Tracker ===")

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

study_hours = [2, 1.5, 3, 2.5, 1, 4, 3]

for day, hours in zip(days, study_hours, strict=True):
    print(f"{day}: {hours} hours")

total_hours = sum(study_hours)
average_hours = total_hours / len(study_hours)

print(f"\nTotal study hours: {total_hours}")
print(f"Average daily hours: {average_hours:.2f}")
print(f"Maximum study hours: {max(study_hours)}")
print(f"Minimum study hours: {min(study_hours)}")