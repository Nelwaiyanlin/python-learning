# Topic: Sorting
# Objective: Understand sorting techniques, custom sorting keys,
# lambda expressions, and practical ranking systems in Python.


# Example 1: Ascending order
print("=== Example 1: Ascending Order ===")

numbers = [45, 12, 89, 34, 67, 23]

numbers.sort()

print(numbers)


# Example 2: Descending order
print("\n=== Example 2: Descending Order ===")

numbers = [45, 12, 89, 34, 67, 23]

numbers.sort(reverse=True)

print(numbers)


# Example 3: Sorted function
print("\n=== Example 3: Sorted Function ===")

numbers = [50, 20, 40, 10, 30]

sorted_numbers = sorted(numbers)

print(f"Original list: {numbers}")
print(f"Sorted list: {sorted_numbers}")


# Example 4: Sort strings alphabetically
print("\n=== Example 4: Alphabetical Sorting ===")

languages = ["Python", "Java", "C++", "Go", "JavaScript"]

print(sorted(languages))


# Example 5: Case-insensitive sorting
print("\n=== Example 5: Case-Insensitive Sorting ===")

names = ["wai", "Alice", "john", "David", "emma"]

sorted_names = sorted(names, key=str.lower)

print(sorted_names)


# Example 6: Sort by string length
print("\n=== Example 6: Sort by Length ===")

words = ["Python", "AI", "Programming", "Web", "Developer"]

sorted_words = sorted(words, key=len)

print(sorted_words)


# Example 7: Sort by absolute value
print("\n=== Example 7: Absolute Value Sorting ===")

numbers = [-50, 10, -5, 30, -20, 1]

sorted_numbers = sorted(numbers, key=abs)

print(sorted_numbers)


# Example 8: Sort a tuple
print("\n=== Example 8: Tuple Sorting ===")

numbers = (50, 20, 10, 40, 30)

sorted_numbers = sorted(numbers)

print(f"Original tuple: {numbers}")
print(f"Sorted list: {sorted_numbers}")
print(f"Sorted tuple: {tuple(sorted_numbers)}")


# Example 9: Sort a set
print("\n=== Example 9: Set Sorting ===")

numbers = {50, 20, 80, 10, 30}

sorted_numbers = sorted(numbers)

print(sorted_numbers)


# Example 10: Sort dictionary keys
print("\n=== Example 10: Sort Dictionary Keys ===")

scores = {
    "Wai": 85,
    "Alice": 92,
    "John": 78,
    "David": 88
}

for name in sorted(scores):
    print(f"{name}: {scores[name]}")


# Example 11: Sort dictionary by values
print("\n=== Example 11: Sort Dictionary by Values ===")

ranking = sorted(
    scores.items(),
    key=lambda item: item[1],
    reverse=True
)

for rank, (name, score) in enumerate(ranking, start=1):
    print(f"{rank}. {name}: {score} points")


# Example 12: Basic lambda expression
print("\n=== Example 12: Lambda Expression ===")

numbers = [5, 2, 8, 1, 3]

sorted_numbers = sorted(numbers, key=lambda x: -x)

print(sorted_numbers)


# Example 13: Sort a list of tuples
print("\n=== Example 13: Sort Tuples by Score ===")

students = [
    ("Wai", 85),
    ("Alice", 92),
    ("John", 78),
    ("David", 88),
    ("Emma", 95)
]

sorted_students = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

for name, score in sorted_students:
    print(f"{name}: {score}")


# Example 14: Sort a list of dictionaries
print("\n=== Example 14: Sort Dictionaries ===")

students = [
    {"name": "Wai", "age": 24, "score": 85},
    {"name": "Alice", "age": 22, "score": 92},
    {"name": "John", "age": 21, "score": 78},
    {"name": "David", "age": 23, "score": 88},
    {"name": "Emma", "age": 20, "score": 95}
]

sorted_students = sorted(
    students,
    key=lambda student: student["score"],
    reverse=True
)

for student in sorted_students:
    print(f"{student['name']}: {student['score']} points")


# Example 15: Sort students by age
print("\n=== Example 15: Sort by Age ===")

sorted_by_age = sorted(
    students,
    key=lambda student: student["age"]
)

for student in sorted_by_age:
    print(f"{student['name']}: {student['age']} years old")


# Example 16: Multiple sorting criteria
print("\n=== Example 16: Multiple Sorting Criteria ===")

students = [
    {"name": "Wai", "score": 90},
    {"name": "Alice", "score": 95},
    {"name": "John", "score": 90},
    {"name": "David", "score": 85},
    {"name": "Emma", "score": 95}
]

# Sort by score descending, then name ascending.
ranking = sorted(
    students,
    key=lambda student: (-student["score"], student["name"])
)

for position, student in enumerate(ranking, start=1):
    print(f"{position}. {student['name']}: {student['score']}")


# Example 17: Find the top three scores
print("\n=== Example 17: Top Three Scores ===")

scores = [85, 92, 78, 88, 95, 67, 90, 82]

top_three = sorted(scores, reverse=True)[:3]

print(f"Top three scores: {top_three}")


# Example 18: Remove duplicates and sort
print("\n=== Example 18: Unique Sorted Values ===")

numbers = [5, 3, 1, 5, 2, 3, 8, 1, 9]

unique_numbers = sorted(set(numbers))

print(f"Original numbers: {numbers}")
print(f"Unique sorted numbers: {unique_numbers}")


# Example 19: Sort products by price
print("\n=== Example 19: Product Price Sorting ===")

products = [
    {"name": "Laptop", "price": 120000},
    {"name": "Mouse", "price": 3000},
    {"name": "Keyboard", "price": 8000},
    {"name": "Monitor", "price": 25000},
    {"name": "Headphones", "price": 15000}
]

sorted_products = sorted(
    products,
    key=lambda product: product["price"]
)

for product in sorted_products:
    print(f"{product['name']}: {product['price']:,} yen")


# Example 20: Sort monthly expenses
print("\n=== Example 20: Expense Ranking ===")

expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

sorted_expenses = sorted(
    expenses.items(),
    key=lambda item: item[1],
    reverse=True
)

for rank, (category, amount) in enumerate(
    sorted_expenses, start=1
):
    print(f"{rank}. {category}: {amount:,} yen")


# Example 21: TOEIC score ranking
print("\n=== Example 21: TOEIC Score Ranking ===")

# Sample test records
records = [
    {"test": 1, "listening": 350, "reading": 280},
    {"test": 2, "listening": 390, "reading": 310},
    {"test": 3, "listening": 430, "reading": 340},
    {"test": 4, "listening": 410, "reading": 330}
]

ranked_records = sorted(
    records,
    key=lambda record: record["listening"] + record["reading"],
    reverse=True
)

for rank, record in enumerate(ranked_records, start=1):
    total = record["listening"] + record["reading"]

    print(f"{rank}. Test {record['test']}: {total} points")


# Example 22: Weekly study ranking
print("\n=== Example 22: Weekly Study Ranking ===")

study_hours = {
    "Monday": 2,
    "Tuesday": 1.5,
    "Wednesday": 3,
    "Thursday": 2.5,
    "Friday": 1,
    "Saturday": 4,
    "Sunday": 3
}

study_ranking = sorted(
    study_hours.items(),
    key=lambda item: item[1],
    reverse=True
)

for rank, (day, hours) in enumerate(study_ranking, start=1):
    print(f"{rank}. {day}: {hours} hours")


# Example 23: Filter and sort products
print("\n=== Example 23: Filter and Sort Products ===")

products = [
    {"name": "Laptop", "price": 120000, "stock": 5},
    {"name": "Mouse", "price": 3000, "stock": 10},
    {"name": "Keyboard", "price": 8000, "stock": 0},
    {"name": "Monitor", "price": 25000, "stock": 3},
    {"name": "Headphones", "price": 15000, "stock": 8},
    {"name": "USB Cable", "price": 1000, "stock": 20}
]

budget = 20000

available_products = [
    product for product in products
    if product["price"] <= budget and product["stock"] > 0
]

available_products.sort(key=lambda product: product["price"])

print(f"Budget: {budget:,} yen")

for product in available_products:
    print(f"{product['name']}: {product['price']:,} yen")


# Example 24: Interactive student ranking system
print("\n=== Example 24: Student Ranking System ===")

students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78},
    {"name": "David", "score": 88},
    {"name": "Emma", "score": 95}
]

while True:
    print("\n--- Ranking Menu ---")
    print("1. Sort by highest score")
    print("2. Sort by lowest score")
    print("3. Sort by name")
    print("4. Show top three students")
    print("5. Add student")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            results = sorted(
                students,
                key=lambda student: student["score"],
                reverse=True
            )

        case "2":
            results = sorted(
                students,
                key=lambda student: student["score"]
            )

        case "3":
            results = sorted(
                students,
                key=lambda student: student["name"].lower()
            )

        case "4":
            results = sorted(
                students,
                key=lambda student: student["score"],
                reverse=True
            )[:3]

        case "5":
            name = input("Enter student name: ").strip()

            if not name:
                print("Name cannot be empty.")
                continue

            score = input("Enter score (0-100): ").strip()

            if not score.isdecimal() or not 0 <= int(score) <= 100:
                print("Invalid score.")
                continue

            students.append({
                "name": name,
                "score": int(score)
            })

            print("Student added successfully.")
            continue

        case "6":
            print("Ranking system closed.")
            break

        case _:
            print("Invalid option.")
            continue

    print("\n--- Results ---")

    for position, student in enumerate(results, start=1):
        print(
            f"{position}. {student['name']}: "
            f"{student['score']} points"
        )