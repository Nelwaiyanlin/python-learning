# Topic: Parameters and Arguments
# Objective: Understand how to pass data to functions using
# positional arguments, keyword arguments, and parameter rules.


# Example 1: Single parameter
print("=== Example 1: Single Parameter ===")


def greet(name):
    print(f"Hello, {name}!")


greet("Wai Yan")
greet("Alice")
greet("John")


# Example 2: Multiple parameters
print("\n=== Example 2: Multiple Parameters ===")


def introduce(name, age, country):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")
    print(f"I am from {country}.")


introduce("Wai Yan", 24, "Myanmar")


# Example 3: Positional arguments
print("\n=== Example 3: Positional Arguments ===")


def show_student(name, major, university):
    print(f"Name: {name}")
    print(f"Major: {major}")
    print(f"University: {university}")


show_student(
    "Wai Yan",
    "Information Technology and Media Design",
    "Nippon Institute of Technology"
)


# Example 4: Keyword arguments
print("\n=== Example 4: Keyword Arguments ===")


def display_profile(name, age, country):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")


display_profile(
    country="Myanmar",
    name="Wai Yan",
    age=24
)


# Example 5: Mixing positional and keyword arguments
print("\n=== Example 5: Mixed Arguments ===")


def show_employee(name, department, salary):
    print(f"Employee: {name}")
    print(f"Department: {department}")
    print(f"Salary: {salary:,} yen")


show_employee(
    "Wai",
    department="Engineering",
    salary=300000
)


# Example 6: Arithmetic operations
print("\n=== Example 6: Arithmetic Operations ===")


def calculate(a, b):
    print(f"Addition: {a + b}")
    print(f"Subtraction: {a - b}")
    print(f"Multiplication: {a * b}")

    if b != 0:
        print(f"Division: {a / b}")
    else:
        print("Cannot divide by zero.")


calculate(20, 5)


# Example 7: Passing variables as arguments
print("\n=== Example 7: Variable Arguments ===")


def multiply(a, b):
    return a * b


x = 10
y = 5

result = multiply(x, y)

print(f"Result: {result}")


# Example 8: Passing expressions as arguments
print("\n=== Example 8: Expression Arguments ===")


def square(number):
    return number ** 2


print(square(5 + 3))
print(square(10 - 4))
print(square(3 * 4))


# Example 9: Passing a list
print("\n=== Example 9: List Parameter ===")


def display_languages(languages):
    for index, language in enumerate(languages, start=1):
        print(f"{index}. {language}")


skills = ["Python", "JavaScript", "HTML", "CSS", "Git"]

display_languages(skills)


# Example 10: Passing a tuple
print("\n=== Example 10: Tuple Parameter ===")


def display_coordinates(point):
    x, y = point

    print(f"X coordinate: {x}")
    print(f"Y coordinate: {y}")


coordinates = (10, 25)

display_coordinates(coordinates)


# Example 11: Passing a dictionary
print("\n=== Example 11: Dictionary Parameter ===")


def display_student(student):
    for key, value in student.items():
        print(f"{key.title()}: {value}")


student_data = {
    "name": "Wai Yan",
    "country": "Myanmar",
    "major": "Information Technology",
    "gpa": 3.2
}

display_student(student_data)


# Example 12: Passing a set
print("\n=== Example 12: Set Parameter ===")


def find_common_skills(skills_a, skills_b):
    return skills_a & skills_b


developer_a = {"Python", "HTML", "CSS", "Git"}
developer_b = {"Python", "JavaScript", "Git", "SQL"}

common_skills = find_common_skills(
    developer_a,
    developer_b
)

print(f"Common skills: {sorted(common_skills)}")


# Example 13: Positional-only parameters
print("\n=== Example 13: Positional-Only Parameters ===")


def subtract(a, b, /):
    return a - b


print(subtract(100, 30))

# Invalid usage:
# subtract(a=100, b=30)


# Example 14: Keyword-only parameters
print("\n=== Example 14: Keyword-Only Parameters ===")


def create_account(*, username, country):
    print(f"Username: {username}")
    print(f"Country: {country}")


create_account(
    username="Nelwaiyanlin",
    country="Myanmar"
)

# Invalid usage:
# create_account("Nelwaiyanlin", "Myanmar")


# Example 15: Combined parameter types
print("\n=== Example 15: Combined Parameter Types ===")


def register_student(student_id, /, name, *, major):
    print(f"Student ID: {student_id}")
    print(f"Name: {name}")
    print(f"Major: {major}")


register_student(
    "S001",
    "Wai Yan",
    major="Information Technology"
)


# Example 16: Passing mutable objects
print("\n=== Example 16: Mutable Objects ===")


def add_language(languages, language):
    languages.append(language)


skills = ["Python", "HTML", "CSS"]

print(f"Before: {skills}")

add_language(skills, "JavaScript")

print(f"After: {skills}")


# Example 17: Avoid modifying the original list
print("\n=== Example 17: Avoid Side Effects ===")


def add_item(items, new_item):
    copied_items = items.copy()
    copied_items.append(new_item)

    return copied_items


original_items = ["Laptop", "Mouse"]

updated_items = add_item(original_items, "Keyboard")

print(f"Original: {original_items}")
print(f"Updated: {updated_items}")


# Example 18: Passing immutable objects
print("\n=== Example 18: Immutable Objects ===")


def increase_number(number):
    number += 10
    return number


original_number = 20
updated_number = increase_number(original_number)

print(f"Original number: {original_number}")
print(f"Updated number: {updated_number}")


# Example 19: Parameter type hints
print("\n=== Example 19: Type Hints ===")


def calculate_area(width: float, height: float) -> float:
    """Calculate the area of a rectangle."""
    return width * height


area = calculate_area(5.0, 8.0)

print(f"Area: {area}")


# Example 20: Student score calculator
print("\n=== Example 20: Student Score Calculator ===")


def analyze_scores(name, scores):
    """Calculate and display a student's score statistics."""
    if not scores:
        print("No scores available.")
        return

    total = sum(scores)
    average = total / len(scores)

    print(f"\nStudent: {name}")
    print(f"Total score: {total}")
    print(f"Average score: {average:.2f}")
    print(f"Highest score: {max(scores)}")
    print(f"Lowest score: {min(scores)}")


analyze_scores("Wai", [85, 90, 78])
analyze_scores("Alice", [92, 88, 95])
analyze_scores("John", [70, 75, 80])


# Example 21: TOEIC score analyzer
print("\n=== Example 21: TOEIC Score Analyzer ===")


def analyze_toeic(listening, reading, *, target):
    """Analyze TOEIC scores and calculate remaining points."""
    total = listening + reading
    remaining = max(0, target - total)

    print(f"Listening: {listening}")
    print(f"Reading: {reading}")
    print(f"Total score: {total}")
    print(f"Target score: {target}")
    print(f"Remaining points: {remaining}")

    if total >= target:
        print("Goal achieved!")
    else:
        print("Keep studying!")


analyze_toeic(430, 340, target=900)


# Example 22: Shopping discount calculator
print("\n=== Example 22: Shopping Discount ===")


def calculate_total(price, quantity, *, discount_percent):
    """Calculate the total price after applying a discount."""
    subtotal = price * quantity
    discount = subtotal * discount_percent // 100

    return subtotal - discount


total_price = calculate_total(
    5000,
    3,
    discount_percent=20
)

print(f"Final price: {total_price:,} yen")


# Example 23: Monthly budget analyzer
print("\n=== Example 23: Monthly Budget Analyzer ===")


def analyze_budget(income, expenses):
    """Calculate monthly savings and savings rate."""
    if income <= 0:
        print("Income must be positive.")
        return

    total_expenses = sum(expenses.values())
    savings = income - total_expenses
    savings_rate = savings / income * 100

    print(f"Income: {income:,} yen")
    print(f"Expenses: {total_expenses:,} yen")
    print(f"Savings: {savings:,} yen")
    print(f"Savings rate: {savings_rate:.2f}%")


monthly_expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

analyze_budget(150000, monthly_expenses)


# Example 24: Weekly study progress
print("\n=== Example 24: Weekly Study Progress ===")


def analyze_study_hours(hours, *, weekly_goal):
    """Analyze weekly study progress."""
    if not hours or weekly_goal <= 0:
        print("Invalid study data.")
        return

    total = sum(hours)
    average = total / len(hours)
    progress = total / weekly_goal * 100

    print(f"Total hours: {total}")
    print(f"Daily average: {average:.2f}")
    print(f"Weekly goal: {weekly_goal}")
    print(f"Progress: {progress:.2f}%")

    if total >= weekly_goal:
        print("Weekly goal achieved!")
    else:
        print(f"Remaining hours: {weekly_goal - total:.2f}")


study_hours = [2, 1.5, 3, 2.5, 1, 4, 3]

analyze_study_hours(study_hours, weekly_goal=14)


# Example 25: Interactive grade calculator
print("\n=== Example 25: Grade Calculator ===")


def calculate_grade(score):
    """Return a letter grade based on the score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def display_result(name, score):
    """Display the student's grade and status."""
    grade = calculate_grade(score)
    status = "Pass" if score >= 60 else "Fail"

    print("\n--- Student Result ---")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
    print(f"Status: {status}")


def main():
    """Run the interactive grade calculator."""
    while True:
        name = input("\nEnter student name (or 'exit'): ").strip()

        if name.lower() == "exit":
            print("Grade calculator closed.")
            break

        if not name:
            print("Name cannot be empty.")
            continue

        try:
            score = int(input("Enter score (0-100): "))
        except ValueError:
            print("Please enter an integer.")
            continue

        if not 0 <= score <= 100:
            print("Invalid score.")
            continue

        display_result(name, score)


if __name__ == "__main__":
    main()