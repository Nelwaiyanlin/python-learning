# Topic: Loop Else
# Objective: Understand the else clause in for and while loops


# Example 1: Basic for-else
print("=== Example 1: Basic For-Else ===")

for i in range(1, 6):
    print(i)
else:
    print("Loop completed successfully.")


# Example 2: For-else with break
print("\n=== Example 2: For-Else with Break ===")

for i in range(1, 11):
    if i == 6:
        print("Loop terminated early.")
        break

    print(i)
else:
    print("Loop completed successfully.")


# Example 3: Search for a number
print("\n=== Example 3: Number Search ===")

numbers = [10, 20, 30, 40, 50]
target = 30

for number in numbers:
    if number == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} was not found.")


# Example 4: Search for a missing element
print("\n=== Example 4: Missing Element ===")

languages = ["Python", "JavaScript", "Java", "C++"]
target = "Rust"

for language in languages:
    if language == target:
        print(f"{target} is available.")
        break
else:
    print(f"{target} is not available.")


# Example 5: Basic while-else
print("\n=== Example 5: Basic While-Else ===")

count = 1

while count <= 5:
    print(count)
    count += 1
else:
    print("While loop completed.")


# Example 6: While-else with break
print("\n=== Example 6: While-Else with Break ===")

count = 1

while count <= 10:
    if count == 5:
        print("Stopping the loop.")
        break

    print(count)
    count += 1
else:
    print("Loop completed successfully.")


# Example 7: Prime number checker
print("\n=== Example 7: Prime Number Checker ===")

number = int(input("Enter an integer: "))

if number < 2:
    print(f"{number} is not a prime number.")
else:
    for divisor in range(2, number):
        if number % divisor == 0:
            print(f"{number} is not a prime number.")
            break
    else:
        print(f"{number} is a prime number.")


# Example 8: Check student results
print("\n=== Example 8: Student Results ===")

scores = [85, 92, 78, 88, 95]
passing_score = 60

for score in scores:
    if score < passing_score:
        print("At least one student failed.")
        break
else:
    print("All students passed!")


# Example 9: Number guessing game
print("\n=== Example 9: Number Guessing Game ===")

secret_number = 7
max_attempts = 3

for attempt in range(1, max_attempts + 1):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess == secret_number:
        print("Congratulations! You guessed correctly.")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")
else:
    print("Game over!")
    print(f"The correct answer was {secret_number}.")


# Example 10: Product availability
print("\n=== Example 10: Product Availability ===")

products = ["Laptop", "Keyboard", "Mouse", "Monitor"]

search_item = input("Enter a product name: ").strip().lower()

for product in products:
    if product.lower() == search_item:
        print(f"{product} is available.")
        break
else:
    print("Product not found.")


# Example 11: Check daily study goals
print("\n=== Example 11: Daily Study Goals ===")

study_hours = [2, 3, 2.5, 1.5, 4, 3, 2]
daily_goal = 2

for day, hours in enumerate(study_hours, start=1):
    if hours < daily_goal:
        print(f"Goal not achieved on day {day}.")
        print(f"Study hours: {hours}")
        break
else:
    print("Daily study goal achieved every day!")


# Example 12: Check for duplicate values
print("\n=== Example 12: Duplicate Checker ===")

numbers = [10, 20, 30, 40, 20, 50]
seen = []

for number in numbers:
    if number in seen:
        print(f"Duplicate found: {number}")
        break

    seen.append(number)
else:
    print("No duplicates found.")


# Example 13: Continue with loop else
print("\n=== Example 13: Continue with Else ===")

for number in range(1, 11):
    if number % 2 != 0:
        continue

    print(number)
else:
    print("All even numbers have been displayed.")


# Example 14: Empty list
print("\n=== Example 14: Empty List ===")

items = []

for item in items:
    print(item)
else:
    print("Loop finished without a break.")