# Topic: Higher-Order Functions
# Objective: Understand functions as objects, callbacks,
# closures, function composition, and decorators.

from functools import reduce, wraps
from time import perf_counter


# Example 1: Assign a function to a variable
print("=== Example 1: Functions as Objects ===")


def greet(name):
    return f"Hello, {name}!"


greeting_function = greet

print(greeting_function("Wai Yan"))
print(type(greeting_function))


# Example 2: Pass a function as an argument
print("\n=== Example 2: Function as an Argument ===")


def square(number):
    return number ** 2


def apply_function(func, value):
    return func(value)


print(apply_function(square, 5))


# Example 3: Apply different functions
print("\n=== Example 3: Apply Different Functions ===")


def double(number):
    return number * 2


def triple(number):
    return number * 3


print(apply_function(double, 10))
print(apply_function(triple, 10))
print(apply_function(square, 10))


# Example 4: Calculator using higher-order functions
print("\n=== Example 4: Higher-Order Calculator ===")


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


print(calculate(add, 20, 5))
print(calculate(subtract, 20, 5))
print(calculate(multiply, 20, 5))
print(calculate(divide, 20, 5))


# Example 5: Lambda as an argument
print("\n=== Example 5: Lambda as an Argument ===")

print(apply_function(lambda x: x + 10, 5))
print(apply_function(lambda x: x ** 3, 4))


# Example 6: Return a function
print("\n=== Example 6: Return a Function ===")


def create_greeting():
    def say_hello(name):
        return f"Welcome, {name}!"

    return say_hello


welcome = create_greeting()

print(welcome("Wai Yan"))


# Example 7: Function factory
print("\n=== Example 7: Function Factory ===")


def create_multiplier(factor):
    def multiplier(number):
        return number * factor

    return multiplier


times_two = create_multiplier(2)
times_three = create_multiplier(3)
times_ten = create_multiplier(10)

print(times_two(5))
print(times_three(5))
print(times_ten(5))


# Example 8: Closure
print("\n=== Example 8: Closure ===")


def create_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter = create_counter()

print(counter())
print(counter())
print(counter())


# Example 9: Callback function
print("\n=== Example 9: Callback Function ===")


def process_data(data, callback):
    return [callback(item) for item in data]


numbers = [1, 2, 3, 4, 5]

print(process_data(numbers, square))
print(process_data(numbers, double))
print(process_data(numbers, triple))


# Example 10: Custom map function
print("\n=== Example 10: Custom Map ===")


def custom_map(func, items):
    results = []

    for item in items:
        results.append(func(item))

    return results


numbers = [1, 2, 3, 4, 5]

print(custom_map(square, numbers))
print(custom_map(lambda x: x + 100, numbers))


# Example 11: Custom filter function
print("\n=== Example 11: Custom Filter ===")


def custom_filter(condition, items):
    results = []

    for item in items:
        if condition(item):
            results.append(item)

    return results


numbers = list(range(1, 21))

even_numbers = custom_filter(lambda x: x % 2 == 0, numbers)

print(even_numbers)


# Example 12: Map, filter, and reduce
print("\n=== Example 12: Map, Filter and Reduce ===")

numbers = [1, 2, 3, 4, 5, 6]

doubled = list(map(double, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
total = reduce(add, numbers, 0)

print(f"Doubled: {doubled}")
print(f"Even numbers: {even_numbers}")
print(f"Total: {total}")


# Example 13: Function composition
print("\n=== Example 13: Function Composition ===")


def compose(func_a, func_b):
    def combined(value):
        return func_a(func_b(value))

    return combined


double_then_square = compose(square, double)

print(double_then_square(5))


# Example 14: Store functions in a list
print("\n=== Example 14: Functions in a List ===")

operations = [double, triple, square]

for operation in operations:
    print(f"{operation.__name__}: {operation(5)}")


# Example 15: Store functions in a dictionary
print("\n=== Example 15: Functions in a Dictionary ===")

operations = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide
}

for name, operation in operations.items():
    print(f"{name}: {operation(20, 5)}")


# Example 16: Custom sorting function
print("\n=== Example 16: Custom Sorting ===")


def get_score(student):
    return student["score"]


students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78},
    {"name": "Emma", "score": 95}
]

ranking = sorted(students, key=get_score, reverse=True)

for rank, student in enumerate(ranking, start=1):
    print(f"{rank}. {student['name']}: {student['score']}")


# Example 17: Basic decorator
print("\n=== Example 17: Basic Decorator ===")


def simple_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before function execution.")

        result = func(*args, **kwargs)

        print("After function execution.")

        return result

    return wrapper


@simple_decorator
def say_hello():
    print("Hello, Python!")


say_hello()


# Example 18: Logging decorator
print("\n=== Example 18: Logging Decorator ===")


def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")

        result = func(*args, **kwargs)

        print(f"Result: {result}")

        return result

    return wrapper


@log_function
def calculate_sum(a, b):
    return a + b


calculate_sum(100, 200)


# Example 19: Execution time decorator
print("\n=== Example 19: Execution Time ===")


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        result = func(*args, **kwargs)

        end = perf_counter()

        print(f"Execution time: {end - start:.6f} seconds")

        return result

    return wrapper


@measure_time
def calculate_large_sum():
    return sum(range(1, 100001))


print(f"Result: {calculate_large_sum()}")


# Example 20: Count function calls
print("\n=== Example 20: Function Call Counter ===")


def count_calls(func):
    count = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1

        print(f"Call number: {count}")

        return func(*args, **kwargs)

    return wrapper


@count_calls
def welcome_user(name):
    print(f"Welcome, {name}!")


welcome_user("Wai")
welcome_user("Alice")
welcome_user("John")


# Example 21: Discount function factory
print("\n=== Example 21: Discount Function Factory ===")


def create_discount(percent):
    if not 0 <= percent <= 100:
        raise ValueError("Invalid discount percentage.")

    def apply_discount(price):
        discount = price * percent // 100
        return price - discount

    return apply_discount


regular_discount = create_discount(5)
member_discount = create_discount(10)
premium_discount = create_discount(20)

price = 10000

print(f"Regular: {regular_discount(price):,} yen")
print(f"Member: {member_discount(price):,} yen")
print(f"Premium: {premium_discount(price):,} yen")


# Example 22: TOEIC goal checker factory
print("\n=== Example 22: TOEIC Goal Checker ===")


def create_goal_checker(target):
    def check_score(score):
        remaining = max(0, target - score)

        return {
            "current": score,
            "target": target,
            "remaining": remaining,
            "achieved": score >= target
        }

    return check_score


goal_800 = create_goal_checker(800)
goal_900 = create_goal_checker(900)

print(goal_800(770))
print(goal_900(770))


# Example 23: Student data processing
print("\n=== Example 23: Student Data Processing ===")


def process_students(students, condition):
    return [
        student for student in students
        if condition(student)
    ]


students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 55},
    {"name": "David", "score": 78},
    {"name": "Emma", "score": 95}
]

passed = process_students(
    students,
    lambda student: student["score"] >= 60
)

top_students = process_students(
    students,
    lambda student: student["score"] >= 90
)

print("Passing students:")

for student in passed:
    print(student["name"])

print("\nTop students:")

for student in top_students:
    print(student["name"])


# Example 24: Data processing pipeline
print("\n=== Example 24: Data Processing Pipeline ===")


def pipeline(data, *functions):
    for func in functions:
        data = func(data)

    return data


def remove_negative(numbers):
    return [n for n in numbers if n >= 0]


def remove_duplicates(numbers):
    return list(set(numbers))


def sort_numbers(numbers):
    return sorted(numbers)


def square_numbers(numbers):
    return [n ** 2 for n in numbers]


raw_data = [5, -2, 3, 5, 1, -8, 4, 3, 2]

processed_data = pipeline(
    raw_data,
    remove_negative,
    remove_duplicates,
    sort_numbers,
    square_numbers
)

print(f"Original data: {raw_data}")
print(f"Processed data: {processed_data}")


# Example 25: Interactive higher-order calculator
print("\n=== Example 25: Interactive Calculator ===")


def show_menu():
    print("\n--- Advanced Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


def execute_operation(operation, a, b):
    return operation(a, b)


def main():
    """Run a calculator using higher-order functions."""
    operations = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide
    }

    history = []

    while True:
        show_menu()

        choice = input("Select an option: ").strip()

        if choice == "5":
            print("\n--- Calculation History ---")

            if not history:
                print("No calculations recorded.")

            for index, record in enumerate(history, start=1):
                print(f"{index}. {record}")

            print("Calculator closed.")
            break

        if choice not in operations:
            print("Invalid option.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

        except ValueError:
            print("Please enter valid numbers.")
            continue

        operation = operations[choice]

        result = execute_operation(operation, a, b)

        if result is None:
            print("Cannot divide by zero.")
            continue

        print(f"Result: {result}")

        history.append(
            f"{operation.__name__}({a}, {b}) = {result}"
        )


if __name__ == "__main__":
    main()