# Topic: Functions - Practice Exercises
# Objective: Apply function definitions, parameters, return values,
# recursion, closures, decorators, and higher-order functions
# to practical programming problems.

from functools import wraps
from time import perf_counter


# Exercise 1: Calculator
print("=== Exercise 1: Calculator ===")


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None

    return a / b


def calculate(operation, a, b):
    return operation(a, b)


print(f"Addition: {calculate(add, 20, 5)}")
print(f"Subtraction: {calculate(subtract, 20, 5)}")
print(f"Multiplication: {calculate(multiply, 20, 5)}")
print(f"Division: {calculate(divide, 20, 5)}")


# Exercise 2: Student score analyzer
print("\n=== Exercise 2: Student Score Analyzer ===")


def get_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"

    return "F"


def analyze_scores(name, *scores):
    if not scores:
        return None

    if any(not 0 <= score <= 100 for score in scores):
        return None

    average = sum(scores) / len(scores)

    return {
        "name": name,
        "total": sum(scores),
        "average": round(average, 2),
        "highest": max(scores),
        "lowest": min(scores),
        "grade": get_grade(average),
        "passed": average >= 60
    }


student = analyze_scores("Wai Yan", 95, 85, 90, 80, 100)

if student is not None:
    for key, value in student.items():
        print(f"{key.title()}: {value}")


# Exercise 3: User profile management
print("\n=== Exercise 3: User Profile ===")


def create_profile(**information):
    return information


def display_profile(profile):
    for key, value in profile.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


profile = create_profile(
    name="Wai Yan",
    country="Myanmar",
    location="Japan",
    university="Nippon Institute of Technology",
    career_goal="Software Engineer",
    programming_language="Python"
)

display_profile(profile)


# Exercise 4: TOEIC goal tracker
print("\n=== Exercise 4: TOEIC Goal Tracker ===")


def analyze_toeic(listening, reading, target=900):
    """Calculate TOEIC progress toward a target score."""
    total = listening + reading

    return {
        "listening": listening,
        "reading": reading,
        "total": total,
        "target": target,
        "remaining": max(0, target - total),
        "achieved": total >= target
    }


toeic_result = analyze_toeic(430, 340)

for key, value in toeic_result.items():
    print(f"{key.title()}: {value}")


# Exercise 5: Recursive factorial
print("\n=== Exercise 5: Recursive Factorial ===")


def factorial(n):
    """Calculate the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Expected a non-negative integer.")

    if n <= 1:
        return 1

    return n * factorial(n - 1)


for number in range(1, 11):
    print(f"{number}! = {factorial(number)}")


# Exercise 6: Product ranking system
print("\n=== Exercise 6: Product Ranking ===")

products = [
    {"name": "Laptop", "price": 120000, "rating": 4.8},
    {"name": "Mouse", "price": 3000, "rating": 4.5},
    {"name": "Keyboard", "price": 8000, "rating": 4.7},
    {"name": "Monitor", "price": 25000, "rating": 4.6},
    {"name": "Headphones", "price": 15000, "rating": 4.9}
]


def sort_products(products, key, descending=False):
    """Sort products using a custom sorting key."""
    return sorted(
        products,
        key=key,
        reverse=descending
    )


def display_products(products):
    for index, product in enumerate(products, start=1):
        print(
            f"{index}. {product['name']} | "
            f"{product['price']:,} yen | "
            f"Rating: {product['rating']}"
        )


print("\n--- Lowest Price First ---")

by_price = sort_products(
    products,
    key=lambda product: product["price"]
)

display_products(by_price)

print("\n--- Highest Rating First ---")

by_rating = sort_products(
    products,
    key=lambda product: product["rating"],
    descending=True
)

display_products(by_rating)


# Exercise 7: Savings tracker using a closure
print("\n=== Exercise 7: Savings Tracker ===")


def create_savings_tracker(target):
    """Create a tracker that remembers total savings."""
    total_savings = 0

    def deposit(amount):
        nonlocal total_savings

        if amount <= 0:
            return None

        total_savings += amount

        return {
            "total": total_savings,
            "target": target,
            "remaining": max(0, target - total_savings),
            "achieved": total_savings >= target
        }

    return deposit


savings_tracker = create_savings_tracker(100000)

deposits = [10000, 20000, 15000, 25000, 30000]

for amount in deposits:
    result = savings_tracker(amount)

    if result is not None:
        print(
            f"Deposit: {amount:,} yen | "
            f"Total: {result['total']:,} yen | "
            f"Remaining: {result['remaining']:,} yen"
        )

        if result["achieved"]:
            print("Savings goal achieved!")


# Exercise 8: Execution time decorator
print("\n=== Exercise 8: Execution Time Decorator ===")


def measure_time(func):
    """Measure the execution time of a function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        result = func(*args, **kwargs)

        elapsed = perf_counter() - start

        print(f"Function: {func.__name__}")
        print(f"Execution time: {elapsed:.6f} seconds")

        return result

    return wrapper


@measure_time
def calculate_sum(limit):
    return sum(range(1, limit + 1))


result = calculate_sum(1000000)

print(f"Result: {result:,}")


# Exercise 9: Data processing pipeline
print("\n=== Exercise 9: Data Processing Pipeline ===")


def remove_negative(numbers):
    return [number for number in numbers if number >= 0]


def remove_duplicates(numbers):
    return list(set(numbers))


def sort_numbers(numbers):
    return sorted(numbers)


def square_numbers(numbers):
    return [number ** 2 for number in numbers]


def process_data(data, *functions):
    """Apply multiple functions in sequence."""
    for function in functions:
        data = function(data)

    return data


raw_data = [5, -3, 2, 5, 8, -1, 4, 2, 1, 3]

processed_data = process_data(
    raw_data,
    remove_negative,
    remove_duplicates,
    sort_numbers,
    square_numbers
)

print(f"Original data: {raw_data}")
print(f"Processed data: {processed_data}")


# Exercise 10: Interactive study management application
print("\n=== Exercise 10: Study Management Application ===")


def show_menu():
    """Display the main menu."""
    print("\n========== Study Tracker ==========")
    print("1. Add study record")
    print("2. View all records")
    print("3. Search by subject")
    print("4. Show study statistics")
    print("5. Show subject ranking")
    print("6. Check weekly goal")
    print("7. Delete a record")
    print("8. Update weekly goal")
    print("9. Exit")
    print("===================================")


def get_positive_integer(prompt):
    """Request a positive integer from the user."""
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print("Please enter a positive number.")

        except ValueError:
            print("Please enter a valid integer.")


def add_record(records):
    """Add a new study record."""
    subject = input("Enter subject name: ").strip().upper()

    if not subject:
        print("Subject cannot be empty.")
        return

    minutes = get_positive_integer("Enter study minutes: ")

    records.append({
        "subject": subject,
        "minutes": minutes
    })

    print("Study record added successfully.")


def display_records(records):
    """Display all study records."""
    if not records:
        print("No study records available.")
        return

    print("\n--- Study Records ---")

    for index, record in enumerate(records, start=1):
        print(
            f"{index}. {record['subject']} - "
            f"{record['minutes']} minutes"
        )


def search_records(records):
    """Search study records by subject."""
    subject = input("Enter subject name: ").strip().upper()

    results = [
        record for record in records
        if record["subject"] == subject
    ]

    if not results:
        print("No matching records found.")
        return

    display_records(results)

    total = sum(record["minutes"] for record in results)

    print(f"Total: {total} minutes")


def calculate_total(records):
    """Calculate the total study time in minutes."""
    return sum(record["minutes"] for record in records)


def show_statistics(records):
    """Display study statistics."""
    if not records:
        print("No study records available.")
        return

    minutes = [record["minutes"] for record in records]

    total = calculate_total(records)
    average = total / len(records)

    print("\n--- Study Statistics ---")
    print(f"Total sessions: {len(records)}")
    print(f"Total minutes: {total}")
    print(f"Total hours: {total / 60:.2f}")
    print(f"Average session: {average:.2f} minutes")
    print(f"Longest session: {max(minutes)} minutes")
    print(f"Shortest session: {min(minutes)} minutes")


def subject_ranking(records):
    """Rank subjects by total study time."""
    if not records:
        print("No study records available.")
        return

    subject_totals = {}

    for record in records:
        subject = record["subject"]
        minutes = record["minutes"]

        subject_totals[subject] = (
            subject_totals.get(subject, 0) + minutes
        )

    ranking = sorted(
        subject_totals.items(),
        key=lambda item: (-item[1], item[0])
    )

    print("\n--- Subject Ranking ---")

    for rank, (subject, minutes) in enumerate(
        ranking, start=1
    ):
        print(f"{rank}. {subject}: {minutes} minutes")


def check_weekly_goal(records, goal=840):
    """Calculate progress toward the study goal."""
    total = calculate_total(records)
    progress = total / goal * 100
    remaining = max(0, goal - total)

    print("\n--- Weekly Goal Progress ---")
    print(f"Goal: {goal} minutes")
    print(f"Completed: {total} minutes")
    print(f"Remaining: {remaining} minutes")
    print(f"Progress: {progress:.2f}%")

    if total >= goal:
        print("Congratulations! Weekly goal achieved!")
    else:
        print("Keep studying!")


def delete_record(records):
    """Delete a selected study record."""
    if not records:
        print("No records to delete.")
        return

    display_records(records)

    number = get_positive_integer("Enter record number: ")

    if number > len(records):
        print("Invalid record number.")
        return

    removed = records.pop(number - 1)

    print(f"Deleted: {removed['subject']}")


def main():
    """Run the interactive study tracker."""
    records = []
    weekly_goal = 840

    while True:
        show_menu()

        choice = input("Select an option: ").strip()

        match choice:
            case "1":
                add_record(records)

            case "2":
                display_records(records)

            case "3":
                search_records(records)

            case "4":
                show_statistics(records)

            case "5":
                subject_ranking(records)

            case "6":
                check_weekly_goal(records, weekly_goal)

            case "7":
                delete_record(records)

            case "8":
                weekly_goal = get_positive_integer(
                    "Enter new weekly goal in minutes: "
                )

                print("Weekly goal updated successfully.")

            case "9":
                print("Study tracker closed.")
                break

            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()