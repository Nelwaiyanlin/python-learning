# Topic: Introduction to Functions
# Objective: Understand function definitions, function calls,
# code reusability, and basic program organization in Python.


# Example 1: Define a basic function
print("=== Example 1: Basic Function ===")


def greet():
    print("Hello, Python!")


greet()


# Example 2: Call a function multiple times
print("\n=== Example 2: Multiple Function Calls ===")


def say_hello():
    print("Hello, Wai Yan!")


say_hello()
say_hello()
say_hello()


# Example 3: Function with multiple statements
print("\n=== Example 3: Multiple Statements ===")


def show_profile():
    print("Name: Nel Wai Yan Lin")
    print("Country: Myanmar")
    print("Location: Japan")
    print("Goal: Software Engineer")


show_profile()


# Example 4: Function with local variables
print("\n=== Example 4: Local Variables ===")


def calculate_sum():
    a = 10
    b = 20
    total = a + b

    print(f"Total: {total}")


calculate_sum()


# Example 5: Function with a for loop
print("\n=== Example 5: Function with For Loop ===")


def display_numbers():
    for number in range(1, 11):
        print(number)


display_numbers()


# Example 6: Function with a while loop
print("\n=== Example 6: Countdown Function ===")


def countdown():
    count = 5

    while count > 0:
        print(count)
        count -= 1

    print("Start!")


countdown()


# Example 7: Function with conditional statements
print("\n=== Example 7: Conditional Statements ===")


def check_score():
    score = 85

    if score >= 60:
        print("Pass")
    else:
        print("Fail")


check_score()


# Example 8: Function with a list
print("\n=== Example 8: Function with a List ===")


def show_languages():
    languages = ["Python", "JavaScript", "Java", "C++"]

    for index, language in enumerate(languages, start=1):
        print(f"{index}. {language}")


show_languages()


# Example 9: Function with a dictionary
print("\n=== Example 9: Function with a Dictionary ===")


def show_student_information():
    student = {
        "name": "Wai Yan",
        "university": "Nippon Institute of Technology",
        "major": "Information Technology and Media Design",
        "goal": "Software Engineer"
    }

    for key, value in student.items():
        print(f"{key.title()}: {value}")


show_student_information()


# Example 10: Function with a return value
print("\n=== Example 10: Return Value ===")


def get_lucky_number():
    return 7


number = get_lucky_number()

print(f"Lucky number: {number}")


# Example 11: Function that calculates an average
print("\n=== Example 11: Average Calculator ===")


def calculate_average():
    scores = [85, 92, 78, 88, 95]

    return sum(scores) / len(scores)


average = calculate_average()

print(f"Average score: {average:.2f}")


# Example 12: Function with a parameter
print("\n=== Example 12: Function Parameter ===")


def greet_user(name):
    print(f"Welcome, {name}!")


greet_user("Wai Yan")
greet_user("Alice")
greet_user("John")


# Example 13: Function with multiple parameters
print("\n=== Example 13: Multiple Parameters ===")


def add_numbers(a, b):
    return a + b


print(add_numbers(10, 20))
print(add_numbers(50, 100))
print(add_numbers(25, 75))


# Example 14: Function calling another function
print("\n=== Example 14: Function Calls ===")


def display_header():
    print("=" * 30)
    print("Python Learning System")
    print("=" * 30)


def display_welcome():
    display_header()
    print("Welcome to Python programming!")


display_welcome()


# Example 15: Function with a docstring
print("\n=== Example 15: Function Documentation ===")


def calculate_square(number):
    """Return the square of a given number."""
    return number ** 2


print(calculate_square(5))
print(calculate_square.__doc__)


# Example 16: TOEIC goal calculator
print("\n=== Example 16: TOEIC Goal Calculator ===")


def calculate_remaining_points(current_score, target_score):
    """Calculate the points needed to reach a target score."""
    return max(0, target_score - current_score)


current_score = 770
target_score = 900

remaining_points = calculate_remaining_points(
    current_score,
    target_score
)

print(f"Current score: {current_score}")
print(f"Target score: {target_score}")
print(f"Remaining points: {remaining_points}")


# Example 17: Weekly study calculator
print("\n=== Example 17: Weekly Study Calculator ===")


def calculate_study_hours(hours):
    """Return the total number of study hours."""
    return sum(hours)


def check_study_goal(total_hours, goal):
    """Check whether the weekly study goal has been achieved."""
    if total_hours >= goal:
        return "Goal achieved!"

    return f"You need {goal - total_hours:.1f} more hours."


study_hours = [2, 1.5, 3, 2.5, 1, 4, 3]

total_hours = calculate_study_hours(study_hours)

print(f"Total study hours: {total_hours}")
print(check_study_goal(total_hours, 14))


# Example 18: Shopping discount calculator
print("\n=== Example 18: Discount Calculator ===")


def calculate_discount(price):
    """Calculate the discount amount based on the product price."""
    if price >= 10000:
        return price * 20 // 100
    elif price >= 5000:
        return price * 10 // 100

    return 0


def calculate_final_price(price):
    """Calculate the final price after applying a discount."""
    discount = calculate_discount(price)

    return price - discount


price = 15000

print(f"Original price: {price:,} yen")
print(f"Discount: {calculate_discount(price):,} yen")
print(f"Final price: {calculate_final_price(price):,} yen")


# Example 19: Monthly budget calculator
print("\n=== Example 19: Monthly Budget Calculator ===")


def calculate_total_expenses(expenses):
    """Return the sum of all monthly expenses."""
    return sum(expenses.values())


def calculate_savings(income, expenses):
    """Calculate monthly savings."""
    return income - calculate_total_expenses(expenses)


expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

income = 150000

monthly_savings = calculate_savings(income, expenses)

print(f"Monthly income: {income:,} yen")
print(f"Total expenses: {calculate_total_expenses(expenses):,} yen")
print(f"Monthly savings: {monthly_savings:,} yen")
print(f"Estimated annual savings: {monthly_savings * 12:,} yen")


# Example 20: Interactive calculator application
print("\n=== Example 20: Calculator Application ===")


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient or None for division by zero."""
    if b == 0:
        return None

    return a / b


def show_menu():
    """Display the calculator menu."""
    print("\n--- Calculator Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


def main():
    """Run the interactive calculator."""
    while True:
        show_menu()

        choice = input("Select an option: ").strip()

        if choice == "5":
            print("Calculator closed.")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid option.")
            continue

        try:
            a = float(input("Enter the first number: "))
            b = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        match choice:
            case "1":
                result = add(a, b)

            case "2":
                result = subtract(a, b)

            case "3":
                result = multiply(a, b)

            case "4":
                result = divide(a, b)

        if result is None:
            print("Cannot divide by zero.")
        else:
            print(f"Result: {result}")


if __name__ == "__main__":
    main()