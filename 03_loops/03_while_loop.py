# Topic: While Loops
# Objective: Understand condition-based iteration in Python


# Example 1: Basic while loop
print("=== Example 1: Basic While Loop ===")

count = 1

while count <= 10:
    print(count)
    count += 1


# Example 2: Countdown
print("\n=== Example 2: Countdown ===")

countdown = 10

while countdown > 0:
    print(countdown)
    countdown -= 1

print("Start!")


# Example 3: Sum of numbers
print("\n=== Example 3: Sum Calculator ===")

number = 1
total = 0

while number <= 100:
    total += number
    number += 1

print(f"Sum of numbers from 1 to 100: {total}")


# Example 4: Even numbers
print("\n=== Example 4: Even Numbers ===")

number = 2

while number <= 20:
    print(number)
    number += 2


# Example 5: Multiplication table
print("\n=== Example 5: Multiplication Table ===")

number = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(f"{number} x {i} = {number * i}")
    i += 1


# Example 6: Input validation
print("\n=== Example 6: Input Validation ===")

score = int(input("Enter a score (0-100): "))

while score < 0 or score > 100:
    print("Invalid score. Please try again.")
    score = int(input("Enter a score (0-100): "))

print(f"Valid score: {score}")


# Example 7: Number guessing game
print("\n=== Example 7: Number Guessing Game ===")

secret_number = 7
guess = None
attempts = 0

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct!")

print(f"Total attempts: {attempts}")


# Example 8: Savings goal simulator
print("\n=== Example 8: Savings Goal Simulator ===")

savings = 0
monthly_savings = 20000
target_savings = 500000
months = 0

while savings < target_savings:
    savings += monthly_savings
    months += 1

    print(f"Month {months}: {savings:,} yen")

print("Savings goal achieved!")
print(f"Total months required: {months}")


# Example 9: Study time tracker
print("\n=== Example 9: Study Time Tracker ===")

target_hours = 100
daily_study_hours = 2
total_hours = 0
days = 0

while total_hours < target_hours:
    total_hours += daily_study_hours
    days += 1

print(f"Target study hours: {target_hours}")
print(f"Daily study hours: {daily_study_hours}")
print(f"Days required: {days}")


# Example 10: Calculate factorial
print("\n=== Example 10: Factorial Calculator ===")

number = int(input("Enter a non-negative integer: "))

while number < 0:
    print("Please enter a non-negative integer.")
    number = int(input("Enter a number: "))

factorial = 1
i = 1

while i <= number:
    factorial *= i
    i += 1

print(f"{number}! = {factorial}")


# Example 11: Simple ATM simulator
print("\n=== Example 11: ATM Simulator ===")

balance = 50000
choice = ""

while choice != "4":
    print("\n--- ATM Menu ---")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            print(f"Current balance: {balance:,} yen")

        case "2":
            amount = int(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Deposit successful.")
                print(f"New balance: {balance:,} yen")
            else:
                print("Invalid amount.")

        case "3":
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print("Withdrawal successful.")
                print(f"Remaining balance: {balance:,} yen")

        case "4":
            print("Thank you for using the ATM.")

        case _:
            print("Invalid option.")