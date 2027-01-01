# Topic: Dictionaries
# Objective: Understand key-value pairs, dictionary methods,
# data manipulation, and practical applications in Python.


# Example 1: Create a dictionary
print("=== Example 1: Create a Dictionary ===")

student = {
    "name": "Wai Yan",
    "age": 24,
    "country": "Myanmar",
    "major": "Information Technology",
    "gpa": 3.2
}

print(student)
print(type(student))


# Example 2: Access dictionary values
print("\n=== Example 2: Access Values ===")

print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"Country: {student['country']}")
print(f"GPA: {student['gpa']}")


# Example 3: Get method
print("\n=== Example 3: Get Method ===")

print(student.get("name"))
print(student.get("email"))
print(student.get("phone", "Not available"))


# Example 4: Modify dictionary values
print("\n=== Example 4: Modify Values ===")

student["gpa"] = 3.5
student["age"] = 25

print(student)


# Example 5: Add new key-value pairs
print("\n=== Example 5: Add New Data ===")

student["university"] = "Nippon Institute of Technology"
student["goal"] = "Software Engineer"

print(student)


# Example 6: Update multiple values
print("\n=== Example 6: Update Method ===")

student.update({
    "age": 24,
    "gpa": 3.2,
    "language": "Python"
})

print(student)


# Example 7: Dictionary keys
print("\n=== Example 7: Keys ===")

print(student.keys())

for key in student.keys():
    print(key)


# Example 8: Dictionary values
print("\n=== Example 8: Values ===")

print(student.values())

for value in student.values():
    print(value)


# Example 9: Dictionary items
print("\n=== Example 9: Items ===")

for key, value in student.items():
    print(f"{key}: {value}")


# Example 10: Check key existence
print("\n=== Example 10: Membership Check ===")

if "name" in student:
    print("Name exists.")

if "email" not in student:
    print("Email is not registered.")


# Example 11: Remove an element using pop
print("\n=== Example 11: Pop ===")

person = {
    "name": "Alice",
    "age": 22,
    "country": "Japan"
}

removed_value = person.pop("age")

print(f"Removed value: {removed_value}")
print(f"Remaining data: {person}")


# Example 12: Remove the last inserted item
print("\n=== Example 12: Popitem ===")

product = {
    "name": "Laptop",
    "price": 120000,
    "stock": 5
}

removed_item = product.popitem()

print(f"Removed item: {removed_item}")
print(f"Remaining data: {product}")


# Example 13: Delete an element
print("\n=== Example 13: Delete ===")

person = {
    "name": "John",
    "age": 25,
    "country": "USA"
}

del person["country"]

print(person)


# Example 14: Clear a dictionary
print("\n=== Example 14: Clear ===")

data = {"a": 1, "b": 2, "c": 3}

data.clear()

print(data)


# Example 15: Copy a dictionary
print("\n=== Example 15: Copy ===")

original = {
    "name": "Wai Yan",
    "score": 85
}

copied = original.copy()
copied["score"] = 95

print(f"Original: {original}")
print(f"Copied: {copied}")


# Example 16: Setdefault method
print("\n=== Example 16: Setdefault ===")

user = {
    "name": "Wai Yan"
}

user.setdefault("country", "Myanmar")
user.setdefault("language", "Python")

print(user)


# Example 17: Create a dictionary using zip
print("\n=== Example 17: Dictionary from Zip ===")

subjects = ["Python", "English", "Mathematics"]
scores = [90, 85, 88]

results = dict(zip(subjects, scores, strict=True))

print(results)


# Example 18: Dictionary comprehension
print("\n=== Example 18: Dictionary Comprehension ===")

squares = {number: number ** 2 for number in range(1, 11)}

print(squares)


# Example 19: Word frequency counter
print("\n=== Example 19: Word Frequency Counter ===")

sentence = "Python is fun and Python is powerful"

words = sentence.lower().split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word, count in word_count.items():
    print(f"{word}: {count}")


# Example 20: Student grade management
print("\n=== Example 20: Student Grade Management ===")

students = {
    "Wai": 85,
    "Alice": 92,
    "John": 58,
    "David": 76,
    "Emma": 95
}

for name, score in students.items():
    status = "Pass" if score >= 60 else "Fail"
    print(f"{name}: {score} - {status}")

average = sum(students.values()) / len(students)

print(f"\nAverage score: {average:.2f}")
print(f"Highest score: {max(students.values())}")
print(f"Lowest score: {min(students.values())}")


# Example 21: Shopping cart calculator
print("\n=== Example 21: Shopping Cart ===")

cart = {
    "Apple": 300,
    "Milk": 250,
    "Bread": 180,
    "Chicken": 800,
    "Coffee": 450
}

total = 0

for product, price in cart.items():
    print(f"{product}: {price:,} yen")
    total += price

print(f"Total price: {total:,} yen")


# Example 22: Monthly expense tracker
print("\n=== Example 22: Monthly Expense Tracker ===")

monthly_budget = 120000

expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

total_expenses = sum(expenses.values())
remaining_budget = monthly_budget - total_expenses

for category, amount in expenses.items():
    percentage = amount / monthly_budget * 100

    print(f"{category}: {amount:,} yen ({percentage:.1f}%)")

print(f"\nMonthly budget: {monthly_budget:,} yen")
print(f"Total expenses: {total_expenses:,} yen")
print(f"Remaining budget: {remaining_budget:,} yen")


# Example 23: TOEIC score tracker
print("\n=== Example 23: TOEIC Score Tracker ===")

current_scores = {
    "Listening": 430,
    "Reading": 340
}

target_scores = {
    "Listening": 470,
    "Reading": 430
}

for section, score in current_scores.items():
    target = target_scores[section]
    remaining = max(0, target - score)

    print(f"\n{section}")
    print(f"Current score: {score}")
    print(f"Target score: {target}")
    print(f"Points needed: {remaining}")

current_total = sum(current_scores.values())
target_total = sum(target_scores.values())

print(f"\nCurrent total: {current_total}")
print(f"Target total: {target_total}")
print(f"Points needed: {max(0, target_total - current_total)}")


# Example 24: Nested dictionary
print("\n=== Example 24: Nested Dictionary ===")

employees = {
    "E001": {
        "name": "Wai",
        "department": "Engineering",
        "skill": "Python"
    },
    "E002": {
        "name": "Alice",
        "department": "Design",
        "skill": "Figma"
    },
    "E003": {
        "name": "John",
        "department": "Development",
        "skill": "JavaScript"
    }
}

for employee_id, information in employees.items():
    print(f"\nEmployee ID: {employee_id}")

    for key, value in information.items():
        print(f"{key}: {value}")


# Example 25: Interactive inventory management system
print("\n=== Example 25: Inventory Management System ===")

inventory = {
    "laptop": 10,
    "mouse": 25,
    "keyboard": 15
}

while True:
    print("\n--- Inventory Menu ---")
    print("1. View inventory")
    print("2. Add stock")
    print("3. Remove stock")
    print("4. Search product")
    print("5. Delete product")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            if not inventory:
                print("Inventory is empty.")
                continue

            print("\n--- Current Inventory ---")

            for product, quantity in inventory.items():
                print(f"{product.title()}: {quantity}")

        case "2":
            product = input("Enter product name: ").strip().lower()

            if not product:
                print("Product name cannot be empty.")
                continue

            quantity = input("Enter quantity: ").strip()

            if not quantity.isdecimal() or int(quantity) <= 0:
                print("Invalid quantity.")
                continue

            inventory[product] = inventory.get(product, 0) + int(quantity)

            print("Stock added successfully.")
            print(f"Current stock: {inventory[product]}")

        case "3":
            product = input("Enter product name: ").strip().lower()

            if product not in inventory:
                print("Product not found.")
                continue

            quantity = input("Enter quantity: ").strip()

            if not quantity.isdecimal() or int(quantity) <= 0:
                print("Invalid quantity.")
                continue

            quantity = int(quantity)

            if quantity > inventory[product]:
                print("Insufficient stock.")
                continue

            inventory[product] -= quantity

            print("Stock removed successfully.")
            print(f"Remaining stock: {inventory[product]}")

        case "4":
            product = input("Enter product name: ").strip().lower()

            if product in inventory:
                print(f"{product.title()}: {inventory[product]}")
            else:
                print("Product not found.")

        case "5":
            product = input("Enter product name: ").strip().lower()

            if product in inventory:
                inventory.pop(product)
                print("Product deleted successfully.")
            else:
                print("Product not found.")

        case "6":
            print("Inventory system closed.")
            break

        case _:
            print("Invalid option.")