# Topic: Return Values
# Objective: Understand return statements, multiple return values,
# early returns, and reusable functions in Python.


# Example 1: Basic return statement
print("=== Example 1: Basic Return ===")


def get_message():
    return "Hello, Python!"


message = get_message()

print(message)


# Example 2: Return a number
print("\n=== Example 2: Return a Number ===")


def get_number():
    return 100


number = get_number()

print(f"Number: {number}")


# Example 3: Return a calculation result
print("\n=== Example 3: Calculation Result ===")


def add(a, b):
    return a + b


result = add(10, 20)

print(f"Result: {result}")


# Example 4: Reuse a return value
print("\n=== Example 4: Reuse Return Values ===")


def square(number):
    return number ** 2


result = square(5)

print(f"Square: {result}")
print(f"Double the result: {result * 2}")
print(f"Result plus 10: {result + 10}")


# Example 5: Print vs return
print("\n=== Example 5: Print vs Return ===")


def print_sum(a, b):
    print(a + b)


def return_sum(a, b):
    return a + b


result_a = print_sum(10, 20)
result_b = return_sum(10, 20)

print(f"Return value of print_sum: {result_a}")
print(f"Return value of return_sum: {result_b}")


# Example 6: Return a Boolean value
print("\n=== Example 6: Boolean Return ===")


def is_even(number):
    return number % 2 == 0


print(is_even(10))
print(is_even(7))
print(is_even(24))


# Example 7: Use return values in conditions
print("\n=== Example 7: Conditional Return ===")


def is_passing(score):
    return score >= 60


score = 85

if is_passing(score):
    print("You passed!")
else:
    print("You failed.")


# Example 8: Multiple return statements
print("\n=== Example 8: Multiple Return Statements ===")


def get_grade(score):
    if not 0 <= score <= 100:
        return "Invalid score"

    if score >= 90:
        return "A"

    if score >= 80:
        return "B"

    if score >= 70:
        return "C"

    if score >= 60:
        return "D"

    return "F"


print(get_grade(95))
print(get_grade(85))
print(get_grade(72))
print(get_grade(55))
print(get_grade(120))


# Example 9: Early return
print("\n=== Example 9: Early Return ===")


def divide(a, b):
    if b == 0:
        return None

    return a / b


result = divide(20, 0)

if result is None:
    print("Cannot divide by zero.")
else:
    print(f"Result: {result}")


# Example 10: Return multiple values
print("\n=== Example 10: Multiple Return Values ===")


def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


total, difference, product = calculate(20, 5)

print(f"Addition: {total}")
print(f"Subtraction: {difference}")
print(f"Multiplication: {product}")


# Example 11: Return a tuple
print("\n=== Example 11: Return a Tuple ===")


def get_coordinates():
    return (10, 25)


x, y = get_coordinates()

print(f"X: {x}")
print(f"Y: {y}")


# Example 12: Return a list
print("\n=== Example 12: Return a List ===")


def generate_squares(limit):
    return [number ** 2 for number in range(1, limit + 1)]


squares = generate_squares(10)

print(squares)


# Example 13: Return a dictionary
print("\n=== Example 13: Return a Dictionary ===")


def create_student(name, age, major):
    return {
        "name": name,
        "age": age,
        "major": major
    }


student = create_student(
    "Wai Yan",
    24,
    "Information Technology"
)

for key, value in student.items():
    print(f"{key.title()}: {value}")


# Example 14: Return a set
print("\n=== Example 14: Return a Set ===")


def get_unique_values(numbers):
    return set(numbers)


numbers = [1, 2, 2, 3, 4, 4, 5]

unique_numbers = get_unique_values(numbers)

print(sorted(unique_numbers))


# Example 15: Return None
print("\n=== Example 15: Return None ===")


def find_student(students, name):
    for student in students:
        if student["name"] == name:
            return student

    return None


students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78}
]

print(find_student(students, "Wai"))
print(find_student(students, "David"))


# Example 16: Function composition
print("\n=== Example 16: Function Composition ===")


def double(number):
    return number * 2


def add_five(number):
    return number + 5


result = add_five(double(10))

print(f"Result: {result}")


# Example 17: Return type hints
print("\n=== Example 17: Return Type Hints ===")


def calculate_area(width: float, height: float) -> float:
    """Return the area of a rectangle."""
    return width * height


area = calculate_area(5.0, 8.0)

print(f"Area: {area}")


# Example 18: Student score analysis
print("\n=== Example 18: Student Score Analysis ===")


def analyze_scores(scores):
    """Return basic statistics for a collection of scores."""
    if not scores:
        return None

    return {
        "total": sum(scores),
        "average": sum(scores) / len(scores),
        "highest": max(scores),
        "lowest": min(scores),
        "count": len(scores)
    }


scores = [85, 92, 78, 88, 95]

statistics = analyze_scores(scores)

if statistics is not None:
    for key, value in statistics.items():
        print(f"{key.title()}: {value}")


# Example 19: TOEIC score analyzer
print("\n=== Example 19: TOEIC Score Analyzer ===")


def analyze_toeic(listening, reading, target):
    """Return TOEIC score analysis."""
    total = listening + reading

    return {
        "listening": listening,
        "reading": reading,
        "total": total,
        "target": target,
        "remaining": max(0, target - total),
        "achieved": total >= target
    }


toeic_result = analyze_toeic(430, 340, 900)

for key, value in toeic_result.items():
    print(f"{key.title()}: {value}")


# Example 20: Shopping discount calculator
print("\n=== Example 20: Shopping Discount Calculator ===")


def get_discount_rate(price):
    """Return the discount percentage."""
    if price >= 10000:
        return 20

    if price >= 5000:
        return 10

    return 0


def calculate_final_price(price):
    """Return the discount and final price."""
    rate = get_discount_rate(price)
    discount = price * rate // 100

    return discount, price - discount


price = 15000

discount, final_price = calculate_final_price(price)

print(f"Original price: {price:,} yen")
print(f"Discount: {discount:,} yen")
print(f"Final price: {final_price:,} yen")


# Example 21: Monthly budget analysis
print("\n=== Example 21: Monthly Budget Analysis ===")


def analyze_budget(income, expenses):
    """Return monthly budget statistics."""
    if income <= 0:
        return None

    total_expenses = sum(expenses.values())
    savings = income - total_expenses

    return {
        "income": income,
        "expenses": total_expenses,
        "savings": savings,
        "savings_rate": savings / income * 100,
        "annual_savings": savings * 12
    }


expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

budget = analyze_budget(150000, expenses)

if budget is not None:
    print(f"Income: {budget['income']:,} yen")
    print(f"Expenses: {budget['expenses']:,} yen")
    print(f"Savings: {budget['savings']:,} yen")
    print(f"Savings rate: {budget['savings_rate']:.2f}%")
    print(f"Annual savings: {budget['annual_savings']:,} yen")


# Example 22: Weekly study tracker
print("\n=== Example 22: Weekly Study Tracker ===")


def analyze_study(hours, goal):
    """Return weekly study progress."""
    if not hours or goal <= 0:
        return None

    total = sum(hours)

    return {
        "total": total,
        "average": total / len(hours),
        "progress": total / goal * 100,
        "remaining": max(0, goal - total),
        "achieved": total >= goal
    }


study_hours = [2, 1.5, 3, 2.5, 1, 4, 3]

study_result = analyze_study(study_hours, 14)

if study_result is not None:
    print(f"Total hours: {study_result['total']}")
    print(f"Daily average: {study_result['average']:.2f}")
    print(f"Progress: {study_result['progress']:.2f}%")
    print(f"Goal achieved: {study_result['achieved']}")


# Example 23: Find prime numbers
print("\n=== Example 23: Prime Number Checker ===")


def is_prime(number):
    """Return True if the number is prime."""
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True


prime_numbers = [
    number for number in range(1, 101)
    if is_prime(number)
]

print(f"Prime numbers: {prime_numbers}")
print(f"Total prime numbers: {len(prime_numbers)}")


# Example 24: Interactive student score analyzer
print("\n=== Example 24: Student Score Analyzer ===")


def get_valid_score(subject):
    """Get a valid integer score from the user."""
    while True:
        try:
            score = int(input(f"Enter {subject} score: "))

            if 0 <= score <= 100:
                return score

            print("Score must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid integer.")


def calculate_student_result(scores):
    """Return a summary of the student's performance."""
    total = sum(scores.values())
    average = total / len(scores)

    return {
        "total": total,
        "average": average,
        "grade": get_grade(average),
        "highest": max(scores.values()),
        "lowest": min(scores.values()),
        "passed": average >= 60
    }


def display_student_result(name, scores, result):
    """Display the student's score report."""
    print("\n=== Student Report ===")
    print(f"Name: {name}")

    for subject, score in scores.items():
        print(f"{subject}: {score}")

    print(f"Total: {result['total']}")
    print(f"Average: {result['average']:.2f}")
    print(f"Grade: {result['grade']}")
    print(f"Highest score: {result['highest']}")
    print(f"Lowest score: {result['lowest']}")

    status = "Pass" if result["passed"] else "Fail"

    print(f"Status: {status}")


def main():
    """Run the student score analyzer."""
    while True:
        name = input(
            "\nEnter student name (or 'exit'): "
        ).strip()

        if name.lower() == "exit":
            print("Student score analyzer closed.")
            break

        if not name:
            print("Name cannot be empty.")
            continue

        subjects = ["Python", "English", "Mathematics"]

        scores = {}

        for subject in subjects:
            scores[subject] = get_valid_score(subject)

        result = calculate_student_result(scores)

        display_student_result(name, scores, result)


if __name__ == "__main__":
    main()