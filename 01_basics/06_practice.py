# Topic: Python Basics - Practice Exercises
# Objective: Apply variables, operators, type conversion,
# input/output, and string manipulation


# Exercise 1: Personal Profile
print("=== Exercise 1: Personal Profile ===")

name = input("Enter your name: ").strip().title()
age = int(input("Enter your age: "))
country = input("Enter your country: ").strip().title()

future_age = age + 10

print("\n--- Personal Profile ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")
print(f"Age after 10 years: {future_age}")


# Exercise 2: Bill Split Calculator
print("\n=== Exercise 2: Bill Split Calculator ===")

total_amount = int(input("Enter total amount: "))
people = int(input("Enter number of people: "))

amount_per_person = total_amount // people
remainder = total_amount % people

print("\n--- Bill Summary ---")
print(f"Each person pays: {amount_per_person} yen")
print(f"Remaining amount: {remainder} yen")


# Exercise 3: BMI Calculator
print("\n=== Exercise 3: BMI Calculator ===")

height_cm = float(input("Enter height (cm): "))
weight_kg = float(input("Enter weight (kg): "))

height_m = height_cm / 100
bmi = weight_kg / (height_m ** 2)

print("\n--- BMI Result ---")
print(f"Your BMI: {bmi:.2f}")


# Exercise 4: Email Generator
print("\n=== Exercise 4: Email Generator ===")

full_name = input("Enter your full name: ")

username = full_name.strip().lower().replace(" ", ".")
email = username + "@example.com"

print("\n--- Generated Email ---")
print(f"Email: {email}")


# Exercise 5: Password Validation
print("\n=== Exercise 5: Password Validation ===")

password = input("Enter a sample password: ")

has_min_length = len(password) >= 8
contains_at = "@" in password
has_no_spaces = " " not in password

meets_conditions = has_min_length and contains_at and has_no_spaces

print("\n--- Validation Results ---")
print(f"At least 8 characters: {has_min_length}")
print(f"Contains @: {contains_at}")
print(f"No spaces: {has_no_spaces}")
print(f"Meets all conditions: {meets_conditions}")