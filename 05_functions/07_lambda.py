# Topic: Lambda Functions
# Objective: Understand anonymous functions and their applications
# in data transformation, filtering, sorting, and aggregation.

from functools import reduce


# Example 1: Basic lambda function
print("=== Example 1: Basic Lambda ===")

print((lambda x: x ** 2)(5))


# Example 2: Lambda with multiple arguments
print("\n=== Example 2: Multiple Arguments ===")

print((lambda a, b: a + b)(10, 20))
print((lambda a, b: a * b)(5, 6))


# Example 3: Lambda with three arguments
print("\n=== Example 3: Three Arguments ===")

result = (lambda a, b, c: a + b + c)(10, 20, 30)

print(f"Result: {result}")


# Example 4: Conditional lambda
print("\n=== Example 4: Conditional Lambda ===")

result = (lambda x: "Even" if x % 2 == 0 else "Odd")(7)

print(result)


# Example 5: Lambda with map
print("\n=== Example 5: Map Function ===")

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))

print(f"Original: {numbers}")
print(f"Squares: {squares}")


# Example 6: Double all numbers
print("\n=== Example 6: Double Numbers ===")

numbers = [10, 20, 30, 40, 50]

doubled = list(map(lambda x: x * 2, numbers))

print(doubled)


# Example 7: Convert strings to uppercase
print("\n=== Example 7: Uppercase Conversion ===")

languages = ["python", "javascript", "java", "html"]

uppercase = list(map(lambda x: x.upper(), languages))

print(uppercase)


# Example 8: Calculate string lengths
print("\n=== Example 8: String Lengths ===")

words = ["Python", "Programming", "Developer", "AI"]

lengths = list(map(len, words))

print(lengths)


# Example 9: Map with multiple lists
print("\n=== Example 9: Multiple Lists ===")

list_a = [1, 2, 3, 4, 5]
list_b = [10, 20, 30, 40, 50]

results = list(map(lambda a, b: a + b, list_a, list_b))

print(results)


# Example 10: Temperature conversion
print("\n=== Example 10: Temperature Conversion ===")

celsius = [0, 10, 20, 25, 30, 35, 40]

fahrenheit = list(map(lambda c: c * 9 / 5 + 32, celsius))

print(f"Celsius: {celsius}")
print(f"Fahrenheit: {fahrenheit}")


# Example 11: Filter even numbers
print("\n=== Example 11: Filter Even Numbers ===")

numbers = list(range(1, 21))

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)


# Example 12: Filter odd numbers
print("\n=== Example 12: Filter Odd Numbers ===")

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

print(odd_numbers)


# Example 13: Filter positive numbers
print("\n=== Example 13: Positive Numbers ===")

numbers = [-10, 5, -3, 8, 0, 12, -7, 20]

positive_numbers = list(filter(lambda x: x > 0, numbers))

print(positive_numbers)


# Example 14: Filter passing scores
print("\n=== Example 14: Passing Scores ===")

scores = [85, 45, 72, 90, 58, 66, 40, 100]

passed = list(filter(lambda score: score >= 60, scores))
failed = list(filter(lambda score: score < 60, scores))

print(f"Passed: {passed}")
print(f"Failed: {failed}")


# Example 15: Filter long words
print("\n=== Example 15: Long Words ===")

words = ["AI", "Python", "Java", "Programming", "Developer"]

long_words = list(filter(lambda word: len(word) >= 6, words))

print(long_words)


# Example 16: Lambda with sorted
print("\n=== Example 16: Sort by Score ===")

students = [
    ("Wai", 85),
    ("Alice", 92),
    ("John", 78),
    ("David", 88),
    ("Emma", 95)
]

ranking = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

for rank, (name, score) in enumerate(ranking, start=1):
    print(f"{rank}. {name}: {score}")


# Example 17: Sort by multiple conditions
print("\n=== Example 17: Multiple Sorting Conditions ===")

students = [
    {"name": "Wai", "score": 90},
    {"name": "Alice", "score": 95},
    {"name": "John", "score": 90},
    {"name": "Emma", "score": 95}
]

ranking = sorted(
    students,
    key=lambda student: (-student["score"], student["name"])
)

for student in ranking:
    print(f"{student['name']}: {student['score']}")


# Example 18: Lambda with max and min
print("\n=== Example 18: Maximum and Minimum ===")

students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78}
]

highest = max(students, key=lambda student: student["score"])
lowest = min(students, key=lambda student: student["score"])

print(f"Highest: {highest}")
print(f"Lowest: {lowest}")


# Example 19: Reduce function
print("\n=== Example 19: Reduce Function ===")

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers, 0)

print(f"Total: {total}")


# Example 20: Multiply numbers using reduce
print("\n=== Example 20: Product Using Reduce ===")

numbers = [1, 2, 3, 4, 5]

product = reduce(lambda a, b: a * b, numbers, 1)

print(f"Product: {product}")


# Example 21: Combine map and filter
print("\n=== Example 21: Map and Filter ===")

numbers = list(range(1, 11))

result = list(
    map(
        lambda x: x ** 2,
        filter(lambda x: x % 2 == 0, numbers)
    )
)

print(f"Squares of even numbers: {result}")


# Example 22: List comprehension comparison
print("\n=== Example 22: List Comprehension Comparison ===")

numbers = list(range(1, 11))

result_lambda = list(map(lambda x: x ** 2, numbers))

result_comprehension = [x ** 2 for x in numbers]

print(f"Lambda: {result_lambda}")
print(f"Comprehension: {result_comprehension}")
print(f"Same result: {result_lambda == result_comprehension}")


# Example 23: Product discount calculator
print("\n=== Example 23: Discount Calculator ===")

prices = [1000, 2500, 5000, 8000, 12000]

discounted_prices = list(
    map(lambda price: price * 90 // 100, prices)
)

for original, discounted in zip(prices, discounted_prices):
    print(f"{original:,} yen -> {discounted:,} yen")


# Example 24: TOEIC progress analysis
print("\n=== Example 24: TOEIC Progress Analysis ===")

# Sample test records
scores = [550, 630, 700, 750, 770]

target_score = 900

remaining_points = list(
    map(lambda score: max(0, target_score - score), scores)
)

for score, remaining in zip(scores, remaining_points):
    print(f"Score: {score}, Remaining: {remaining}")

print(f"Highest score: {max(scores)}")
print(f"Average score: {sum(scores) / len(scores):.2f}")


# Example 25: Filter products by budget and stock
print("\n=== Example 25: Product Filtering ===")

products = [
    {"name": "Laptop", "price": 120000, "stock": 5},
    {"name": "Mouse", "price": 3000, "stock": 10},
    {"name": "Keyboard", "price": 8000, "stock": 0},
    {"name": "Monitor", "price": 25000, "stock": 3},
    {"name": "Headphones", "price": 15000, "stock": 8},
    {"name": "USB Cable", "price": 1000, "stock": 20}
]

budget = 20000

available_products = list(
    filter(
        lambda product: (
            product["price"] <= budget
            and product["stock"] > 0
        ),
        products
    )
)

available_products.sort(key=lambda product: product["price"])

for product in available_products:
    print(f"{product['name']}: {product['price']:,} yen")


# Example 26: Lambda inside a function
print("\n=== Example 26: Lambda Inside a Function ===")


def create_multiplier(factor):
    """Return a function that multiplies a number by a factor."""
    return lambda number: number * factor


double = create_multiplier(2)
triple = create_multiplier(3)

print(f"Double: {double(10)}")
print(f"Triple: {triple(10)}")


# Example 27: Interactive student data analyzer
print("\n=== Example 27: Student Data Analyzer ===")


def display_students(students):
    """Display student records."""
    if not students:
        print("No students found.")
        return

    for index, student in enumerate(students, start=1):
        print(
            f"{index}. {student['name']} - "
            f"{student['score']} points"
        )


def main():
    """Run the interactive student data analyzer."""
    students = [
        {"name": "Wai", "score": 85},
        {"name": "Alice", "score": 92},
        {"name": "John", "score": 55},
        {"name": "David", "score": 78},
        {"name": "Emma", "score": 95},
        {"name": "Michael", "score": 45}
    ]

    while True:
        print("\n--- Student Data Analyzer ---")
        print("1. Show all students")
        print("2. Show passing students")
        print("3. Show failing students")
        print("4. Sort by highest score")
        print("5. Sort by lowest score")
        print("6. Show top three students")
        print("7. Show class statistics")
        print("8. Add student")
        print("9. Exit")

        choice = input("Select an option: ").strip()

        match choice:
            case "1":
                display_students(students)

            case "2":
                passed = list(
                    filter(
                        lambda student: student["score"] >= 60,
                        students
                    )
                )

                display_students(passed)

            case "3":
                failed = list(
                    filter(
                        lambda student: student["score"] < 60,
                        students
                    )
                )

                display_students(failed)

            case "4":
                ranking = sorted(
                    students,
                    key=lambda student: student["score"],
                    reverse=True
                )

                display_students(ranking)

            case "5":
                ranking = sorted(
                    students,
                    key=lambda student: student["score"]
                )

                display_students(ranking)

            case "6":
                top_three = sorted(
                    students,
                    key=lambda student: student["score"],
                    reverse=True
                )[:3]

                display_students(top_three)

            case "7":
                scores = list(
                    map(lambda student: student["score"], students)
                )

                average = sum(scores) / len(scores)

                print("\n--- Class Statistics ---")
                print(f"Total students: {len(scores)}")
                print(f"Highest score: {max(scores)}")
                print(f"Lowest score: {min(scores)}")
                print(f"Average score: {average:.2f}")

            case "8":
                name = input("Enter student name: ").strip()

                if not name:
                    print("Name cannot be empty.")
                    continue

                try:
                    score = int(input("Enter score (0-100): "))
                except ValueError:
                    print("Please enter a valid integer.")
                    continue

                if not 0 <= score <= 100:
                    print("Invalid score.")
                    continue

                students.append({
                    "name": name,
                    "score": score
                })

                print("Student added successfully.")

            case "9":
                print("Student data analyzer closed.")
                break

            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()