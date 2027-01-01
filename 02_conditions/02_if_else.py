# Topic: If-Else Statements
# Objective: Execute different actions based on conditions

# Example 1: Exam result
score = int(input("Enter your exam score: "))

if score >= 60:
    print("You passed the exam.")
else:
    print("You failed the exam.")


# Example 2: Even or odd number
number = int(input("\nEnter an integer: "))

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


# Example 3: TOEIC goal checker
toeic_score = int(input("\nEnter your TOEIC score: "))
target_score = 900

if toeic_score >= target_score:
    print("Congratulations! You achieved your goal.")
else:
    remaining_points = target_score - toeic_score
    print(f"You need {remaining_points} more points.")


# Example 4: Budget checker
balance = int(input("\nEnter your balance: "))
price = int(input("Enter the product price: "))

if balance >= price:
    print("You can afford this product.")
    print(f"Remaining balance: {balance - price} yen")
else:
    print("Insufficient balance.")
    print(f"You need {price - balance} more yen.")


# Example 5: Study goal checker
study_hours = float(input("\nEnter your study hours: "))
daily_goal = 2

if study_hours >= daily_goal:
    print("Daily study goal achieved!")
else:
    remaining_hours = daily_goal - study_hours
    print(f"You need to study {remaining_hours:.1f} more hours.")