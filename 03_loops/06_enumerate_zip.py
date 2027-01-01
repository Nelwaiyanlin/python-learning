# Topic: Enumerate and Zip
# Objective: Learn efficient iteration using enumerate() and zip()


# Example 1: Basic enumerate
print("=== Example 1: Basic Enumerate ===")

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

for index, language in enumerate(languages):
    print(f"Index {index}: {language}")


# Example 2: Start numbering from 1
print("\n=== Example 2: Custom Start Index ===")

for index, language in enumerate(languages, start=1):
    print(f"{index}. {language}")


# Example 3: Enumerate a string
print("\n=== Example 3: String Enumeration ===")

word = "Python"

for index, character in enumerate(word):
    print(f"Index {index}: {character}")


# Example 4: Find the position of an element
print("\n=== Example 4: Find Element Position ===")

fruits = ["Apple", "Orange", "Banana", "Mango", "Grape"]
target = "Banana"
found = False

for index, fruit in enumerate(fruits):
    if fruit == target:
        print(f"{target} found at index {index}")
        found = True
        break

if not found:
    print("Fruit not found.")


# Example 5: Basic zip
print("\n=== Example 5: Basic Zip ===")

names = ["Wai", "John", "Alice", "David"]
scores = [85, 92, 78, 95]

for name, score in zip(names, scores):
    print(f"{name}: {score} points")


# Example 6: Combine three lists
print("\n=== Example 6: Multiple Lists ===")

names = ["Wai", "John", "Alice"]
ages = [24, 22, 21]
countries = ["Myanmar", "USA", "Japan"]

for name, age, country in zip(names, ages, countries):
    print(f"{name} is {age} years old and from {country}.")


# Example 7: Create a dictionary using zip
print("\n=== Example 7: Dictionary Creation ===")

subjects = ["Python", "English", "Mathematics"]
scores = [90, 85, 88]

results = dict(zip(subjects, scores))

print(results)


# Example 8: Calculate total shopping cost
print("\n=== Example 8: Shopping Calculator ===")

products = ["Apple", "Milk", "Bread", "Chicken"]
prices = [150, 220, 180, 500]
quantities = [3, 2, 1, 2]

total_cost = 0

for product, price, quantity in zip(products, prices, quantities):
    subtotal = price * quantity
    total_cost += subtotal

    print(f"{product}: {price} x {quantity} = {subtotal} yen")

print(f"Total cost: {total_cost:,} yen")


# Example 9: Weekly study tracker
print("\n=== Example 9: Weekly Study Tracker ===")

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

total_hours = 0

for day, hours in zip(days, study_hours):
    print(f"{day}: {hours} hours")
    total_hours += hours

average_hours = total_hours / len(days)

print(f"Total study hours: {total_hours}")
print(f"Average daily study hours: {average_hours:.2f}")


# Example 10: Combine enumerate and zip
print("\n=== Example 10: Enumerate with Zip ===")

students = ["Wai", "John", "Alice", "David"]
scores = [85, 92, 78, 95]

for index, (student, score) in enumerate(zip(students, scores), start=1):
    print(f"{index}. {student}: {score} points")


# Example 11: TOEIC score analysis
print("\n=== Example 11: TOEIC Score Analysis ===")

sections = ["Listening", "Reading"]
current_scores = [430, 340]
target_scores = [470, 430]

current_total = 0
target_total = 0

for section, current, target in zip(
    sections, current_scores, target_scores
):
    remaining = max(0, target - current)

    current_total += current
    target_total += target

    print(f"\n{section}")
    print(f"Current score: {current}")
    print(f"Target score: {target}")
    print(f"Remaining points: {remaining}")

print(f"\nCurrent total: {current_total}")
print(f"Target total: {target_total}")
print(f"Points needed: {max(0, target_total - current_total)}")


# Example 12: Monthly budget tracker
print("\n=== Example 12: Monthly Budget Tracker ===")

categories = ["Rent", "Food", "Transport", "Utilities", "Others"]
expenses = [50000, 30000, 10000, 8000, 12000]

monthly_budget = 120000
total_expenses = 0

for index, (category, expense) in enumerate(
    zip(categories, expenses), start=1
):
    print(f"{index}. {category}: {expense:,} yen")
    total_expenses += expense

remaining_budget = monthly_budget - total_expenses

print(f"\nMonthly budget: {monthly_budget:,} yen")
print(f"Total expenses: {total_expenses:,} yen")

if remaining_budget >= 0:
    print(f"Remaining budget: {remaining_budget:,} yen")
else:
    print(f"Over budget by {-remaining_budget:,} yen")


# Example 13: Zip with different list lengths
print("\n=== Example 13: Different List Lengths ===")

letters = ["A", "B", "C", "D"]
numbers = [1, 2, 3]

for letter, number in zip(letters, numbers):
    print(f"{letter}: {number}")


# Example 14: Convert enumerate and zip to lists
print("\n=== Example 14: Convert to Lists ===")

languages = ["Python", "Java", "JavaScript"]
levels = ["Beginner", "Beginner", "Intermediate"]

numbered_languages = list(enumerate(languages, start=1))
combined_languages = list(zip(languages, levels))

print(numbered_languages)
print(combined_languages)