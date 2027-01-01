# Topic: Default Arguments
# Objective: Understand default parameter values, optional arguments,
# keyword arguments, and mutable default argument behavior.


# Example 1: Basic default argument
print("=== Example 1: Basic Default Argument ===")


def greet(name="Guest"):
    print(f"Hello, {name}!")


greet()
greet("Wai Yan")
greet("Alice")


# Example 2: Multiple default arguments
print("\n=== Example 2: Multiple Default Arguments ===")


def introduce(name="Guest", age=20, country="Japan"):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")


introduce()
introduce("Wai Yan", 24, "Myanmar")


# Example 3: Required and optional parameters
print("\n=== Example 3: Required and Optional Parameters ===")


def show_student(name, university="Nippon Institute of Technology"):
    print(f"Name: {name}")
    print(f"University: {university}")


show_student("Wai Yan")
show_student("Alice", "Tokyo University")


# Example 4: Override default values
print("\n=== Example 4: Override Default Values ===")


def calculate_power(base, exponent=2):
    return base ** exponent


print(calculate_power(5))
print(calculate_power(5, 3))
print(calculate_power(2, 10))


# Example 5: Default keyword arguments
print("\n=== Example 5: Keyword Arguments ===")


def create_profile(name, language="Python", country="Japan"):
    print(f"Name: {name}")
    print(f"Language: {language}")
    print(f"Country: {country}")


create_profile("Wai Yan")
create_profile("Alice", language="JavaScript")
create_profile("John", country="Singapore")


# Example 6: Default Boolean parameter
print("\n=== Example 6: Boolean Parameter ===")


def display_message(message, uppercase=False):
    if uppercase:
        return message.upper()

    return message


print(display_message("Hello, Python!"))
print(display_message("Hello, Python!", uppercase=True))


# Example 7: Default numerical parameter
print("\n=== Example 7: Numerical Parameter ===")


def calculate_total(price, quantity=1):
    return price * quantity


print(calculate_total(1000))
print(calculate_total(1000, 3))


# Example 8: Shipping fee calculator
print("\n=== Example 8: Shipping Fee Calculator ===")


def calculate_order_total(price, shipping_fee=500):
    return price + shipping_fee


print(f"Standard shipping: {calculate_order_total(3000):,} yen")
print(f"Free shipping: {calculate_order_total(3000, 0):,} yen")
print(f"Express shipping: {calculate_order_total(3000, 1000):,} yen")


# Example 9: Discount calculator
print("\n=== Example 9: Discount Calculator ===")


def apply_discount(price, discount_percent=10):
    discount = price * discount_percent // 100

    return price - discount


print(f"Default discount: {apply_discount(10000):,} yen")
print(f"20% discount: {apply_discount(10000, 20):,} yen")
print(f"No discount: {apply_discount(10000, 0):,} yen")


# Example 10: Grade evaluation
print("\n=== Example 10: Grade Evaluation ===")


def check_pass(score, passing_score=60):
    return "Pass" if score >= passing_score else "Fail"


print(check_pass(65))
print(check_pass(65, 70))
print(check_pass(85, 80))


# Example 11: TOEIC goal calculator
print("\n=== Example 11: TOEIC Goal Calculator ===")


def check_toeic(current_score, target_score=900):
    remaining = max(0, target_score - current_score)

    return {
        "current": current_score,
        "target": target_score,
        "remaining": remaining,
        "achieved": current_score >= target_score
    }


result = check_toeic(770)

for key, value in result.items():
    print(f"{key.title()}: {value}")


# Example 12: Daily study goal
print("\n=== Example 12: Daily Study Goal ===")


def check_study_goal(hours, goal=2):
    if hours >= goal:
        return "Daily goal achieved!"

    return f"You need {goal - hours:.1f} more hours."


print(check_study_goal(1.5))
print(check_study_goal(3))
print(check_study_goal(3, 4))


# Example 13: Generate a number sequence
print("\n=== Example 13: Number Sequence ===")


def generate_numbers(start=1, stop=11, step=1):
    return list(range(start, stop, step))


print(generate_numbers())
print(generate_numbers(1, 21))
print(generate_numbers(2, 21, 2))
print(generate_numbers(10, 0, -1))


# Example 14: Round decimal numbers
print("\n=== Example 14: Decimal Precision ===")


def format_number(number, precision=2):
    return round(number, precision)


print(format_number(3.14159265))
print(format_number(3.14159265, 4))
print(format_number(3.14159265, 1))


# Example 15: Keyword-only default arguments
print("\n=== Example 15: Keyword-Only Defaults ===")


def register_user(name, *, role="User", active=True):
    return {
        "name": name,
        "role": role,
        "active": active
    }


print(register_user("Wai"))
print(register_user("Alice", role="Admin"))
print(register_user("John", active=False))


# Example 16: Default None value
print("\n=== Example 16: Default None ===")


def welcome_user(name=None):
    if name is None:
        return "Welcome, Guest!"

    return f"Welcome, {name}!"


print(welcome_user())
print(welcome_user("Wai Yan"))


# Example 17: Mutable default argument problem
print("\n=== Example 17: Mutable Default Argument ===")


# Intentionally demonstrates a common Python mistake.
def add_item_wrong(item, items=[]):
    items.append(item)
    return items


print(add_item_wrong("Apple"))
print(add_item_wrong("Banana"))
print(add_item_wrong("Orange"))


# Example 18: Correct mutable default argument
print("\n=== Example 18: Safe Default Argument ===")


def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)

    return items


print(add_item("Apple"))
print(add_item("Banana"))
print(add_item("Orange"))


# Example 19: Default dictionary parameter
print("\n=== Example 19: Default Dictionary ===")


def create_settings(settings=None):
    if settings is None:
        settings = {
            "theme": "light",
            "language": "English",
            "notifications": True
        }

    return settings


default_settings = create_settings()

custom_settings = create_settings({
    "theme": "dark",
    "language": "Japanese",
    "notifications": False
})

print(f"Default settings: {default_settings}")
print(f"Custom settings: {custom_settings}")


# Example 20: Default arguments with type hints
print("\n=== Example 20: Type Hints ===")


def calculate_salary(
    hourly_rate: int,
    hours: float,
    bonus: int = 0
) -> float:
    """Calculate total earnings before deductions."""
    return hourly_rate * hours + bonus


salary = calculate_salary(1200, 80)

print(f"Monthly earnings: {salary:,.0f} yen")

salary_with_bonus = calculate_salary(1200, 80, 5000)

print(f"Earnings with bonus: {salary_with_bonus:,.0f} yen")


# Example 21: Monthly savings simulator
print("\n=== Example 21: Savings Simulator ===")


def calculate_savings(monthly_amount, months=12):
    """Calculate savings without interest."""
    return monthly_amount * months


print(f"One year: {calculate_savings(20000):,} yen")
print(f"Two years: {calculate_savings(20000, 24):,} yen")
print(f"Five years: {calculate_savings(20000, 60):,} yen")


# Example 22: Generate a student report
print("\n=== Example 22: Student Report ===")


def generate_report(name, scores, passing_score=60):
    """Generate a student performance report."""
    if not scores:
        return None

    average = sum(scores) / len(scores)

    return {
        "name": name,
        "average": round(average, 2),
        "highest": max(scores),
        "lowest": min(scores),
        "status": "Pass" if average >= passing_score else "Fail"
    }


report = generate_report("Wai Yan", [85, 90, 78])

if report is not None:
    for key, value in report.items():
        print(f"{key.title()}: {value}")


# Example 23: Travel progress calculator
print("\n=== Example 23: Travel Progress Calculator ===")


def calculate_travel_progress(visited, total=47):
    """Calculate travel completion percentage."""
    if total <= 0 or not 0 <= visited <= total:
        return None

    return {
        "visited": visited,
        "remaining": total - visited,
        "progress": round(visited / total * 100, 2)
    }


travel = calculate_travel_progress(10)

if travel is not None:
    print(f"Visited: {travel['visited']}")
    print(f"Remaining: {travel['remaining']}")
    print(f"Progress: {travel['progress']}%")


# Example 24: Interactive shopping calculator
print("\n=== Example 24: Shopping Calculator ===")


def calculate_order(
    price,
    quantity=1,
    *,
    discount_percent=0,
    shipping_fee=500
):
    """Calculate an order summary."""
    subtotal = price * quantity
    discount = subtotal * discount_percent // 100
    total = subtotal - discount + shipping_fee

    return {
        "subtotal": subtotal,
        "discount": discount,
        "shipping_fee": shipping_fee,
        "total": total
    }


def display_order(order):
    """Display an order summary."""
    print("\n--- Order Summary ---")
    print(f"Subtotal: {order['subtotal']:,} yen")
    print(f"Discount: {order['discount']:,} yen")
    print(f"Shipping fee: {order['shipping_fee']:,} yen")
    print(f"Total payment: {order['total']:,} yen")


def main():
    """Run the interactive shopping calculator."""
    while True:
        print("\n--- Shopping Calculator ---")
        print("1. Standard order")
        print("2. Member discount (10%)")
        print("3. Premium discount (20% + free shipping)")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "4":
            print("Shopping calculator closed.")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid option.")
            continue

        try:
            price = int(input("Enter product price: "))
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter valid integers.")
            continue

        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive.")
            continue

        match choice:
            case "1":
                order = calculate_order(price, quantity)

            case "2":
                order = calculate_order(
                    price,
                    quantity,
                    discount_percent=10
                )

            case "3":
                order = calculate_order(
                    price,
                    quantity,
                    discount_percent=20,
                    shipping_fee=0
                )

        display_order(order)


if __name__ == "__main__":
    main()