# Topic: If Statements
# Objective: Understand basic conditional statements

# Example 1: Age check
age = 24

if age >= 18:
    print("You are an adult.")

# Example 2: Exam result
score = 85

if score >= 60:
    print("You passed the exam.")

# Example 3: Even number
number = 10

if number % 2 == 0:
    print("The number is even.")

# Example 4: TOEIC goal
toeic_score = 770
target_score = 900

if toeic_score < target_score:
    remaining_points = target_score - toeic_score
    print(f"You need {remaining_points} more points.")

# Example 5: Temperature check
temperature = float(input("Enter temperature: "))

if temperature >= 30:
    print("It is hot today.")