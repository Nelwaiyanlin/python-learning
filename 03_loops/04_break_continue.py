# Topic: Break and Continue
# Objective: Learn how to control loop execution using break and continue


# Example 1: Basic break statement
print("=== Example 1: Basic Break ===")

for i in range(1, 11):
    if i == 6:
        break

    print(i)


# Example 2: Basic continue statement
print("\n=== Example 2: Basic Continue ===")

for i in range(1, 11):
    if i == 5:
        continue

    print(i)


# Example 3: Search for a target number
print("\n=== Example 3: Search for a Target ===")

numbers = [12, 25, 38, 47, 56, 63, 79]
target = 47
found = False

for number in numbers:
    print(f"Checking: {number}")

    if number == target:
        found = True
        print("Target found!")
        break

if not found:
    print("Target not found.")


# Example 4: Skip odd numbers
print("\n=== Example 4: Skip Odd Numbers ===")

for number in range(1, 21):
    if number % 2 != 0:
        continue

    print(number)


# Example 5: Skip invalid scores
print("\n=== Example 5: Filter Invalid Scores ===")

scores = [85, 92, -10, 78, 105, 88, 95]

total = 0
valid_count = 0

for score in scores:
    if score < 0 or score > 100:
        print(f"Skipping invalid score: {score}")
        continue

    total += score
    valid_count += 1

if valid_count > 0:
    average = total / valid_count
    print(f"Valid scores: {valid_count}")
    print(f"Average score: {average:.2f}")
else:
    print("No valid scores.")


# Example 6: While loop with break
print("\n=== Example 6: While Loop with Break ===")

count = 0

while True:
    count += 1
    print(count)

    if count >= 5:
        print("Loop terminated.")
        break


# Example 7: While loop with continue
print("\n=== Example 7: While Loop with Continue ===")

number = 0

while number < 10:
    number += 1

    if number == 3 or number == 7:
        continue

    print(number)


# Example 8: Number guessing game
print("\n=== Example 8: Number Guessing Game ===")

secret_number = 7
max_attempts = 5
attempts = 0

while attempts < max_attempts:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess < 1 or guess > 10:
        print("Invalid number. Try again.")
        continue

    attempts += 1

    if guess == secret_number:
        print("Correct! You win!")
        break

    if guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    print(f"Remaining attempts: {max_attempts - attempts}")

if attempts == max_attempts and guess != secret_number:
    print(f"Game over! The answer was {secret_number}.")

print(f"Total attempts: {attempts}")


# Example 9: Shopping cart calculator
print("\n=== Example 9: Shopping Cart Calculator ===")

total_price = 0
item_count = 0

while True:
    price = int(input("Enter item price (0 to finish): "))

    if price == 0:
        break

    if price < 0:
        print("Invalid price. Please try again.")
        continue

    total_price += price
    item_count += 1

print(f"Total items: {item_count}")
print(f"Total price: {total_price:,} yen")


# Example 10: Study goal tracker
print("\n=== Example 10: Study Goal Tracker ===")

daily_hours = [2, 1.5, 0, 3, 2, 4, 3]
target_hours = 10

total_hours = 0
study_days = 0

for hours in daily_hours:
    if hours <= 0:
        continue

    total_hours += hours
    study_days += 1

    if total_hours >= target_hours:
        print("Study goal achieved!")
        break

print(f"Total study hours: {total_hours}")
print(f"Study days: {study_days}")


# Example 11: Interactive menu
print("\n=== Example 11: Interactive Menu ===")

while True:
    print("\n--- Main Menu ---")
    print("1. Show profile")
    print("2. Show learning goal")
    print("3. Show programming languages")
    print("4. Exit")

    choice = input("Select an option: ").strip()

    if choice == "4":
        print("Goodbye!")
        break

    if choice not in ("1", "2", "3"):
        print("Invalid option. Please try again.")
        continue

    match choice:
        case "1":
            print("Name: Nel Wai Yan Lin")
            print("Country: Myanmar")
            print("Currently living in Japan.")

        case "2":
            print("Become a software engineer.")

        case "3":
            print("Python, JavaScript, and more.")