# Topic: Variable Scope
# Objective: Understand local, enclosing, global, and built-in
# scopes, including global and nonlocal statements.


# Example 1: Local variable
print("=== Example 1: Local Variable ===")


def show_local_variable():
    message = "This is a local variable."
    print(message)


show_local_variable()


# Example 2: Global variable
print("\n=== Example 2: Global Variable ===")

country = "Myanmar"


def show_country():
    print(f"Country: {country}")


show_country()

print(f"Outside function: {country}")


# Example 3: Local and global variables
print("\n=== Example 3: Local and Global Variables ===")

x = 100


def display_number():
    x = 50
    print(f"Local x: {x}")


display_number()

print(f"Global x: {x}")


# Example 4: Same variable name in different functions
print("\n=== Example 4: Independent Local Variables ===")


def function_a():
    value = 10
    print(f"Function A: {value}")


def function_b():
    value = 20
    print(f"Function B: {value}")


function_a()
function_b()


# Example 5: Function parameters and local scope
print("\n=== Example 5: Parameter Scope ===")

name = "Wai Yan"


def greet(name):
    print(f"Hello, {name}!")


greet("Alice")

print(f"Global name: {name}")


# Example 6: Global keyword
print("\n=== Example 6: Global Keyword ===")

counter = 0


def increase_counter():
    global counter
    counter += 1


increase_counter()
increase_counter()
increase_counter()

print(f"Counter: {counter}")


# Example 7: Modify a global variable
print("\n=== Example 7: Modify Global Variable ===")

language = "Python"


def change_language():
    global language
    language = "JavaScript"


print(f"Before: {language}")

change_language()

print(f"After: {language}")


# Example 8: Avoid global variables using return
print("\n=== Example 8: Avoid Global Variables ===")


def increment(number):
    return number + 1


count = 0

count = increment(count)
count = increment(count)
count = increment(count)

print(f"Count: {count}")


# Example 9: Enclosing scope
print("\n=== Example 9: Enclosing Scope ===")


def outer_function():
    message = "Hello from the outer function!"

    def inner_function():
        print(message)

    inner_function()


outer_function()


# Example 10: Nested local variables
print("\n=== Example 10: Nested Local Variables ===")


def outer():
    number = 100

    def inner():
        number = 50
        print(f"Inner number: {number}")

    inner()

    print(f"Outer number: {number}")


outer()


# Example 11: Nonlocal keyword
print("\n=== Example 11: Nonlocal Keyword ===")


def demonstrate_nonlocal():
    value = 10

    def modify_value():
        nonlocal value
        value = 100

    print(f"Before: {value}")

    modify_value()

    print(f"After: {value}")


demonstrate_nonlocal()


# Example 12: Nonlocal counter
print("\n=== Example 12: Nonlocal Counter ===")


def create_counter():
    count = 0

    def increase():
        nonlocal count
        count += 1
        return count

    return increase


counter_function = create_counter()

print(counter_function())
print(counter_function())
print(counter_function())


# Example 13: Independent counters
print("\n=== Example 13: Independent Counters ===")

counter_a = create_counter()
counter_b = create_counter()

print(f"Counter A: {counter_a()}")
print(f"Counter A: {counter_a()}")
print(f"Counter B: {counter_b()}")
print(f"Counter A: {counter_a()}")
print(f"Counter B: {counter_b()}")


# Example 14: Built-in scope
print("\n=== Example 14: Built-in Scope ===")

numbers = [10, 20, 30, 40, 50]

print(f"Length: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Maximum: {max(numbers)}")
print(f"Minimum: {min(numbers)}")


# Example 15: LEGB rule
print("\n=== Example 15: LEGB Rule ===")

scope_name = "Global"


def demonstrate_legb():
    scope_name = "Enclosing"

    def inner():
        scope_name = "Local"
        print(f"Inner scope: {scope_name}")

    inner()

    print(f"Outer scope: {scope_name}")


demonstrate_legb()

print(f"Module scope: {scope_name}")


# Example 16: Read a global variable
print("\n=== Example 16: Read Global Variable ===")

TAX_RATE = 0.10


def calculate_tax(price):
    return price * TAX_RATE


print(f"Tax: {calculate_tax(10000):,.0f} yen")


# Example 17: Local variable lifetime
print("\n=== Example 17: Local Variable Lifetime ===")


def temporary_counter():
    count = 0
    count += 1
    return count


print(temporary_counter())
print(temporary_counter())
print(temporary_counter())


# Example 18: Mutable object behavior
print("\n=== Example 18: Mutable Objects ===")

skills = ["Python", "HTML", "CSS"]


def add_skill(skill):
    skills.append(skill)


print(f"Before: {skills}")

add_skill("JavaScript")

print(f"After: {skills}")


# Example 19: Avoid unintended side effects
print("\n=== Example 19: Avoid Side Effects ===")


def add_new_skill(current_skills, new_skill):
    updated_skills = current_skills.copy()
    updated_skills.append(new_skill)

    return updated_skills


original_skills = ["Python", "HTML", "CSS"]

updated_skills = add_new_skill(original_skills, "Git")

print(f"Original skills: {original_skills}")
print(f"Updated skills: {updated_skills}")


# Example 20: Constant values
print("\n=== Example 20: Constants ===")

PASSING_SCORE = 60
MAX_SCORE = 100
MIN_SCORE = 0


def evaluate_score(score):
    if not MIN_SCORE <= score <= MAX_SCORE:
        return "Invalid score"

    if score >= PASSING_SCORE:
        return "Pass"

    return "Fail"


print(evaluate_score(85))
print(evaluate_score(45))
print(evaluate_score(120))


# Example 21: Handle a local variable access error
print("\n=== Example 21: NameError ===")


def create_local_value():
    private_value = 500
    print(f"Inside function: {private_value}")


create_local_value()

try:
    print(private_value)
except NameError:
    print("The local variable is not accessible outside the function.")


# Example 22: UnboundLocalError
print("\n=== Example 22: UnboundLocalError ===")

balance = 10000


def incorrect_update():
    # Intentionally demonstrates a scope error.
    balance += 5000
    return balance


try:
    incorrect_update()
except UnboundLocalError:
    print("Cannot use a local variable before assigning a value.")


# Example 23: Correct balance update
print("\n=== Example 23: Correct Balance Update ===")


def update_balance(current_balance, amount):
    return current_balance + amount


balance = 10000

balance = update_balance(balance, 5000)

print(f"Updated balance: {balance:,} yen")


# Example 24: TOEIC progress tracker using a closure
print("\n=== Example 24: TOEIC Progress Tracker ===")


def create_toeic_tracker(target_score):
    best_score = 0

    def update_score(score):
        nonlocal best_score

        if score > best_score:
            best_score = score

        remaining = max(0, target_score - best_score)

        return {
            "current": score,
            "best": best_score,
            "target": target_score,
            "remaining": remaining
        }

    return update_score


toeic_tracker = create_toeic_tracker(900)

# Sample test records
test_scores = [630, 700, 750, 730, 770]

for score in test_scores:
    result = toeic_tracker(score)

    print(
        f"Current: {result['current']} | "
        f"Best: {result['best']} | "
        f"Remaining: {result['remaining']}"
    )


# Example 25: Study time tracker using nonlocal
print("\n=== Example 25: Study Time Tracker ===")


def create_study_tracker(weekly_goal):
    total_hours = 0

    def add_hours(hours):
        nonlocal total_hours

        if hours < 0:
            return None

        total_hours += hours

        return {
            "total": total_hours,
            "remaining": max(0, weekly_goal - total_hours),
            "achieved": total_hours >= weekly_goal
        }

    return add_hours


study_tracker = create_study_tracker(14)

daily_hours = [2, 1.5, 3, 2.5, 1, 4, 3]

for day, hours in enumerate(daily_hours, start=1):
    result = study_tracker(hours)

    if result is not None:
        print(
            f"Day {day}: "
            f"Total = {result['total']} hours, "
            f"Remaining = {result['remaining']} hours"
        )


# Example 26: Interactive bank account simulator
print("\n=== Example 26: Bank Account Simulator ===")


def create_bank_account(initial_balance):
    """Create an account with an independent balance."""
    balance = initial_balance

    def deposit(amount):
        nonlocal balance

        if amount <= 0:
            return "Invalid deposit amount."

        balance += amount

        return f"Deposit successful. Balance: {balance:,} yen"

    def withdraw(amount):
        nonlocal balance

        if amount <= 0:
            return "Invalid withdrawal amount."

        if amount > balance:
            return "Insufficient balance."

        balance -= amount

        return f"Withdrawal successful. Balance: {balance:,} yen"

    def get_balance():
        return balance

    return deposit, withdraw, get_balance


def main():
    """Run the interactive bank account simulator."""
    deposit, withdraw, get_balance = create_bank_account(50000)

    while True:
        print("\n--- Bank Account Menu ---")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            print(f"Current balance: {get_balance():,} yen")

        elif choice in ("2", "3"):
            try:
                amount = int(input("Enter amount: "))
            except ValueError:
                print("Please enter a valid integer.")
                continue

            if choice == "2":
                print(deposit(amount))
            else:
                print(withdraw(amount))

        elif choice == "4":
            print("Bank account simulator closed.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()