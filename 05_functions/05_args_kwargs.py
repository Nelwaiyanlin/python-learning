# Topic: *args and **kwargs
# Objective: Understand variable-length arguments, argument
# unpacking, and flexible function design in Python.


# Example 1: Basic *args
print("=== Example 1: Basic *args ===")


def show_numbers(*args):
    print(args)
    print(type(args))


show_numbers(10, 20, 30, 40, 50)


# Example 2: Sum unlimited numbers
print("\n=== Example 2: Sum Calculator ===")


def add_numbers(*numbers):
    return sum(numbers)


print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(1, 2, 3, 4, 5))
print(add_numbers())


# Example 3: Calculate average
print("\n=== Example 3: Average Calculator ===")


def calculate_average(*numbers):
    if not numbers:
        return None

    return sum(numbers) / len(numbers)


print(calculate_average(80, 90, 100))
print(calculate_average(10, 20, 30, 40))
print(calculate_average())


# Example 4: Find maximum and minimum
print("\n=== Example 4: Maximum and Minimum ===")


def find_extremes(*numbers):
    if not numbers:
        return None

    return max(numbers), min(numbers)


highest, lowest = find_extremes(85, 92, 78, 88, 95)

print(f"Highest: {highest}")
print(f"Lowest: {lowest}")


# Example 5: Multiply multiple numbers
print("\n=== Example 5: Multiplication ===")


def multiply_numbers(*numbers):
    result = 1

    for number in numbers:
        result *= number

    return result


print(multiply_numbers(2, 3, 4))
print(multiply_numbers(5, 10))
print(multiply_numbers(1, 2, 3, 4, 5))


# Example 6: Iterate over *args
print("\n=== Example 6: Iterate Over Arguments ===")


def display_languages(*languages):
    for index, language in enumerate(languages, start=1):
        print(f"{index}. {language}")


display_languages(
    "Python",
    "JavaScript",
    "Java",
    "C++",
    "Go"
)


# Example 7: Required parameter with *args
print("\n=== Example 7: Required Parameter ===")


def introduce(name, *skills):
    print(f"Name: {name}")
    print("Skills:")

    for skill in skills:
        print(f"- {skill}")


introduce("Wai Yan", "Python", "HTML", "CSS", "Git")


# Example 8: Basic **kwargs
print("\n=== Example 8: Basic **kwargs ===")


def show_information(**kwargs):
    print(kwargs)
    print(type(kwargs))


show_information(
    name="Wai Yan",
    age=24,
    country="Myanmar"
)


# Example 9: Iterate over **kwargs
print("\n=== Example 9: Dictionary Iteration ===")


def display_profile(**profile):
    for key, value in profile.items():
        print(f"{key.title()}: {value}")


display_profile(
    name="Nel Wai Yan Lin",
    country="Myanmar",
    location="Japan",
    university="Nippon Institute of Technology",
    goal="Software Engineer"
)


# Example 10: Access specific keyword arguments
print("\n=== Example 10: Access Keyword Arguments ===")


def get_user_info(**user):
    name = user.get("name", "Guest")
    country = user.get("country", "Unknown")
    language = user.get("language", "Not specified")

    print(f"Name: {name}")
    print(f"Country: {country}")
    print(f"Language: {language}")


get_user_info(name="Wai", country="Myanmar")


# Example 11: Combine *args and **kwargs
print("\n=== Example 11: Combined Arguments ===")


def show_data(*args, **kwargs):
    print(f"Positional arguments: {args}")
    print(f"Keyword arguments: {kwargs}")


show_data(
    10, 20, 30,
    name="Wai",
    age=24,
    country="Myanmar"
)


# Example 12: Combine different parameter types
print("\n=== Example 12: Parameter Ordering ===")


def register_user(name, *skills, active=True, **details):
    print(f"Name: {name}")
    print(f"Skills: {skills}")
    print(f"Active: {active}")

    for key, value in details.items():
        print(f"{key.title()}: {value}")


register_user(
    "Wai Yan",
    "Python",
    "JavaScript",
    "Git",
    active=True,
    country="Myanmar",
    location="Japan"
)


# Example 13: Unpack a list
print("\n=== Example 13: List Unpacking ===")


def add_three(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

print(add_three(*numbers))


# Example 14: Unpack a tuple
print("\n=== Example 14: Tuple Unpacking ===")


def calculate_area(width, height):
    return width * height


dimensions = (10, 5)

area = calculate_area(*dimensions)

print(f"Area: {area}")


# Example 15: Unpack a dictionary
print("\n=== Example 15: Dictionary Unpacking ===")


def create_student(name, age, major):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Major: {major}")


student = {
    "name": "Wai Yan",
    "age": 24,
    "major": "Information Technology"
}

create_student(**student)


# Example 16: Merge multiple lists
print("\n=== Example 16: Merge Lists ===")

frontend = ["HTML", "CSS", "JavaScript"]
backend = ["Python", "Java", "SQL"]

all_skills = [*frontend, *backend]

print(all_skills)


# Example 17: Merge multiple dictionaries
print("\n=== Example 17: Merge Dictionaries ===")

personal_info = {
    "name": "Wai Yan",
    "country": "Myanmar"
}

education = {
    "university": "Nippon Institute of Technology",
    "major": "Information Technology"
}

profile = {**personal_info, **education}

print(profile)


# Example 18: Student score analyzer
print("\n=== Example 18: Student Score Analyzer ===")


def analyze_scores(name, *scores):
    if not scores:
        return None

    return {
        "name": name,
        "total": sum(scores),
        "average": round(sum(scores) / len(scores), 2),
        "highest": max(scores),
        "lowest": min(scores)
    }


result = analyze_scores("Wai", 85, 90, 78, 92, 95)

if result is not None:
    for key, value in result.items():
        print(f"{key.title()}: {value}")


# Example 19: Subject score management
print("\n=== Example 19: Subject Score Management ===")


def subject_report(**subjects):
    if not subjects:
        return None

    total = sum(subjects.values())
    average = total / len(subjects)

    for subject, score in subjects.items():
        print(f"{subject.title()}: {score}")

    return average


average = subject_report(
    python=95,
    english=85,
    mathematics=90,
    physics=80
)

print(f"Average: {average:.2f}")


# Example 20: Shopping cart calculator
print("\n=== Example 20: Shopping Cart ===")


def calculate_cart(*prices, discount_percent=0):
    subtotal = sum(prices)
    discount = subtotal * discount_percent // 100

    return {
        "items": len(prices),
        "subtotal": subtotal,
        "discount": discount,
        "total": subtotal - discount
    }


cart = calculate_cart(
    1000, 2000, 3000, 4000,
    discount_percent=20
)

print(f"Items: {cart['items']}")
print(f"Subtotal: {cart['subtotal']:,} yen")
print(f"Discount: {cart['discount']:,} yen")
print(f"Total: {cart['total']:,} yen")


# Example 21: Monthly expense tracker
print("\n=== Example 21: Monthly Expense Tracker ===")


def analyze_expenses(income, **expenses):
    if income <= 0:
        return None

    total = sum(expenses.values())
    savings = income - total

    for category, amount in expenses.items():
        print(f"{category.title()}: {amount:,} yen")

    return {
        "expenses": total,
        "savings": savings,
        "savings_rate": savings / income * 100
    }


budget = analyze_expenses(
    150000,
    rent=50000,
    food=30000,
    transportation=8000,
    utilities=10000,
    entertainment=5000,
    others=7000
)

if budget is not None:
    print(f"Total expenses: {budget['expenses']:,} yen")
    print(f"Monthly savings: {budget['savings']:,} yen")
    print(f"Savings rate: {budget['savings_rate']:.2f}%")


# Example 22: TOEIC progress tracker
print("\n=== Example 22: TOEIC Progress Tracker ===")


def analyze_toeic(*scores, target=900):
    if not scores:
        return None

    latest_score = scores[-1]

    return {
        "tests": len(scores),
        "highest": max(scores),
        "average": sum(scores) / len(scores),
        "latest": latest_score,
        "improvement": latest_score - scores[0],
        "remaining": max(0, target - latest_score)
    }


# Sample test records
progress = analyze_toeic(
    550, 630, 700, 750, 770,
    target=900
)

if progress is not None:
    for key, value in progress.items():
        print(f"{key.title()}: {value}")


# Example 23: Weekly study tracker
print("\n=== Example 23: Weekly Study Tracker ===")


def study_report(*hours, weekly_goal=14, **details):
    if not hours or weekly_goal <= 0:
        return None

    total = sum(hours)

    return {
        "student": details.get("student", "Guest"),
        "subject": details.get("subject", "General"),
        "total_hours": total,
        "average_hours": round(total / len(hours), 2),
        "progress": round(total / weekly_goal * 100, 2),
        "achieved": total >= weekly_goal
    }


report = study_report(
    2, 1.5, 3, 2.5, 1, 4, 3,
    weekly_goal=14,
    student="Wai Yan",
    subject="Python"
)

if report is not None:
    for key, value in report.items():
        print(f"{key}: {value}")


# Example 24: Interactive grade management system
print("\n=== Example 24: Grade Management System ===")


def calculate_statistics(*scores):
    """Calculate statistics for multiple scores."""
    if not scores:
        return None

    return {
        "total": sum(scores),
        "average": sum(scores) / len(scores),
        "highest": max(scores),
        "lowest": min(scores)
    }


def get_grade(average):
    """Return a letter grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"

    return "F"


def display_report(name, /, **subjects):
    """Display a student's academic report."""
    statistics = calculate_statistics(*subjects.values())

    if statistics is None:
        print("No scores available.")
        return

    average = statistics["average"]
    grade = get_grade(average)

    print("\n=== Academic Report ===")
    print(f"Student: {name}")

    for subject, score in subjects.items():
        print(f"{subject.title()}: {score}")

    print(f"Total: {statistics['total']}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {statistics['highest']}")
    print(f"Lowest: {statistics['lowest']}")
    print(f"Grade: {grade}")

    status = "Pass" if average >= 60 else "Fail"

    print(f"Status: {status}")


def main():
    """Run the grade management system."""
    while True:
        name = input(
            "\nEnter student name (or 'exit'): "
        ).strip()

        if name.lower() == "exit":
            print("Grade management system closed.")
            break

        if not name:
            print("Name cannot be empty.")
            continue

        subjects = {}

        while True:
            subject = input(
                "Enter subject name (or 'done'): "
            ).strip().lower()

            if subject == "done":
                break

            if not subject:
                print("Subject name cannot be empty.")
                continue

            try:
                score = int(input("Enter score (0-100): "))
            except ValueError:
                print("Please enter a valid integer.")
                continue

            if not 0 <= score <= 100:
                print("Invalid score.")
                continue

            subjects[subject] = score

        display_report(name, **subjects)


if __name__ == "__main__":
    main()