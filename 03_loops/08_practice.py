# Topic: Loops - Practice Exercises
# Objective: Apply loops, conditional statements, and basic
# data processing to solve practical problems.


# Exercise 1: FizzBuzz
print("=== Exercise 1: FizzBuzz ===")

for number in range(1, 101):
    if number % 15 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


# Exercise 2: Prime numbers
print("\n=== Exercise 2: Prime Numbers ===")

prime_count = 0

for number in range(2, 101):
    for divisor in range(2, number):
        if number % divisor == 0:
            break
    else:
        print(number, end=" ")
        prime_count += 1

print(f"\nTotal prime numbers: {prime_count}")


# Exercise 3: Student grade analysis
print("\n=== Exercise 3: Student Grade Analysis ===")

students = ["Wai", "Alice", "John", "David", "Emma"]
scores = [85, 92, 58, 76, 95]

total_score = 0
passed = 0
failed = 0

for index, (student, score) in enumerate(
    zip(students, scores, strict=True), start=1
):
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    if score >= 60:
        passed += 1
    else:
        failed += 1

    total_score += score

    print(f"{index}. {student}: {score} points - Grade {grade}")

average_score = total_score / len(scores)

print(f"\nAverage score: {average_score:.2f}")
print(f"Highest score: {max(scores)}")
print(f"Lowest score: {min(scores)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")


# Exercise 4: TOEIC study tracker
print("\n=== Exercise 4: TOEIC Study Tracker ===")

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

study_minutes = [60, 45, 90, 30, 60, 120, 75]

daily_goal = 60
weekly_goal = 420

total_minutes = 0
achieved_days = 0

for day, minutes in zip(days, study_minutes, strict=True):
    total_minutes += minutes

    if minutes >= daily_goal:
        status = "Achieved"
        achieved_days += 1
    else:
        status = "Not achieved"

    print(f"{day}: {minutes} minutes - {status}")

total_hours = total_minutes / 60
average_minutes = total_minutes / len(days)

print(f"\nTotal study time: {total_hours:.2f} hours")
print(f"Daily average: {average_minutes:.2f} minutes")
print(f"Goal achieved on {achieved_days} days.")

if total_minutes >= weekly_goal:
    print("Weekly goal achieved!")
else:
    remaining = weekly_goal - total_minutes
    print(f"You need {remaining} more minutes.")


# Exercise 5: Shopping cart
print("\n=== Exercise 5: Shopping Cart ===")

total_price = 0
item_count = 0

while True:
    price = int(input("Enter item price (0 to finish): "))

    if price == 0:
        break

    if price < 0:
        print("Invalid price.")
        continue

    total_price += price
    item_count += 1

if total_price >= 10000:
    discount_rate = 20
elif total_price >= 5000:
    discount_rate = 10
else:
    discount_rate = 0

discount = total_price * discount_rate // 100
final_price = total_price - discount

print(f"\nTotal items: {item_count}")
print(f"Original price: {total_price:,} yen")
print(f"Discount: {discount:,} yen")
print(f"Final price: {final_price:,} yen")


# Exercise 6: Number guessing game
print("\n=== Exercise 6: Number Guessing Game ===")

secret_number = 17
max_attempts = 5
attempts = 0

while attempts < max_attempts:
    guess = int(input("Guess a number between 1 and 20: "))

    if not 1 <= guess <= 20:
        print("Invalid number.")
        continue

    attempts += 1

    if guess == secret_number:
        print("Correct! You win!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    print(f"Remaining attempts: {max_attempts - attempts}")

else:
    print("Game over!")
    print(f"The correct answer was {secret_number}.")

print(f"Total attempts: {attempts}")


# Exercise 7: ATM simulator
print("\n=== Exercise 7: ATM Simulator ===")

balance = 50000
total_deposits = 0
total_withdrawals = 0

while True:
    print("\n--- ATM Menu ---")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction summary")
    print("5. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            print(f"Current balance: {balance:,} yen")

        case "2":
            amount = int(input("Enter deposit amount: "))

            if amount <= 0:
                print("Invalid amount.")
                continue

            balance += amount
            total_deposits += amount

            print("Deposit successful.")
            print(f"New balance: {balance:,} yen")

        case "3":
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount.")
                continue

            if amount > balance:
                print("Insufficient balance.")
                continue

            balance -= amount
            total_withdrawals += amount

            print("Withdrawal successful.")
            print(f"Remaining balance: {balance:,} yen")

        case "4":
            print("\n--- Transaction Summary ---")
            print(f"Total deposits: {total_deposits:,} yen")
            print(f"Total withdrawals: {total_withdrawals:,} yen")
            print(f"Current balance: {balance:,} yen")

        case "5":
            print("Thank you for using the ATM.")
            break

        case _:
            print("Invalid option.")


# Exercise 8: Monthly expense tracker
print("\n=== Exercise 8: Monthly Expense Tracker ===")

monthly_budget = 120000

categories = [
    "Rent",
    "Food",
    "Transportation",
    "Utilities",
    "Entertainment",
    "Others"
]

expenses = []
total_expenses = 0

for category in categories:
    amount = int(input(f"Enter {category} expenses: "))

    while amount < 0:
        print("Expenses cannot be negative.")
        amount = int(input(f"Enter {category} expenses: "))

    expenses.append(amount)
    total_expenses += amount

print("\n--- Monthly Expense Report ---")

for index, (category, amount) in enumerate(
    zip(categories, expenses, strict=True), start=1
):
    percentage = amount / monthly_budget * 100

    print(f"{index}. {category}: {amount:,} yen ({percentage:.1f}%)")

remaining_budget = monthly_budget - total_expenses

print(f"\nMonthly budget: {monthly_budget:,} yen")
print(f"Total expenses: {total_expenses:,} yen")

if remaining_budget > 0:
    print(f"Remaining budget: {remaining_budget:,} yen")
elif remaining_budget == 0:
    print("You have used your entire budget.")
else:
    print(f"Over budget by {-remaining_budget:,} yen")

print("\nAll exercises completed!")