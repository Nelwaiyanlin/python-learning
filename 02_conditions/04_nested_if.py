# Topic: Nested If Statements
# Objective: Understand conditions inside other conditions

# Example 1: Gym membership
is_member = True
is_premium = False

if is_member:
    if is_premium:
        print("Access to all gym facilities.")
    else:
        print("Access to standard gym facilities.")
else:
    print("Please register as a member.")


# Example 2: Exam result
score = int(input("\nEnter your exam score: "))

if 0 <= score <= 100:
    if score >= 60:
        if score >= 90:
            print("Excellent! You passed with distinction.")
        else:
            print("You passed the exam.")
    else:
        print("You failed the exam.")
else:
    print("Invalid score.")


# Example 3: Number classification
number = int(input("\nEnter an integer: "))

if number > 0:
    if number % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
elif number < 0:
    if number % 2 == 0:
        print("Negative even number")
    else:
        print("Negative odd number")
else:
    print("Zero")


# Example 4: TOEIC progress tracker
listening = int(input("\nEnter your listening score: "))
reading = int(input("Enter your reading score: "))

if 5 <= listening <= 495 and 5 <= reading <= 495:
    total_score = listening + reading

    print(f"Total score: {total_score}")

    if total_score >= 900:
        print("Congratulations! Target achieved.")
    else:
        remaining = 900 - total_score
        print(f"You need {remaining} more points.")

        if reading < listening:
            print("Focus on improving your reading skills.")
        elif listening < reading:
            print("Focus on improving your listening skills.")
        else:
            print("Improve both skills equally.")
else:
    print("Invalid score.")


# Example 5: Shopping discount
price = int(input("\nEnter product price: "))
membership = input("Are you a member? (yes/no): ").strip().lower()

if price >= 0:
    if membership == "yes":
        if price >= 10000:
            discount_rate = 0.20
        else:
            discount_rate = 0.10
    elif membership == "no":
        discount_rate = 0
    else:
        discount_rate = None
        print("Invalid membership.")

    if discount_rate is not None:
        final_price = price - int(price * discount_rate)
        print(f"Final price: {final_price} yen")
else:
    print("Invalid price.")