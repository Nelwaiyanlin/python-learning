# Topic: Logical Conditions
# Objective: Combine multiple conditions using and, or, and not

# Example 1: AND operator
age = 24
has_ticket = True

if age >= 18 and has_ticket:
    print("Entry allowed.")
else:
    print("Entry denied.")


# Example 2: OR operator
is_student = True
is_member = False

if is_student or is_member:
    print("You are eligible for a discount.")
else:
    print("No discount available.")


# Example 3: NOT operator
is_raining = False

if not is_raining:
    print("You can go for a walk.")
else:
    print("Take an umbrella.")


# Example 4: Score validation
score = int(input("\nEnter your exam score: "))

if score >= 0 and score <= 100:
    print("Valid score.")
else:
    print("Invalid score.")


# Example 5: TOEIC goal checker
listening = int(input("\nEnter listening score: "))
reading = int(input("Enter reading score: "))

if 5 <= listening <= 495 and 5 <= reading <= 495:
    total_score = listening + reading

    print(f"Total score: {total_score}")

    if total_score >= 900 and reading >= 400:
        print("Both study goals achieved!")
    elif total_score >= 900 or reading >= 400:
        print("One study goal achieved.")
    else:
        print("Keep practicing.")
else:
    print("Invalid score.")


# Example 6: Scholarship eligibility
# This is a fictional example for programming practice.

gpa = float(input("\nEnter your GPA: "))
english_score = int(input("Enter your TOEIC score: "))
has_recommendation = input(
    "Do you have a recommendation? (yes/no): "
).strip().lower()

if gpa >= 3.0 and (english_score >= 750 or has_recommendation == "yes"):
    print("You are eligible for the scholarship.")
else:
    print("You are not eligible for the scholarship.")


# Example 7: Online shopping
balance = int(input("\nEnter your balance: "))
price = int(input("Enter product price: "))
in_stock = True

if balance >= price and in_stock and price >= 0:
    print("Purchase successful.")
    print(f"Remaining balance: {balance - price} yen")
else:
    print("Purchase failed.")