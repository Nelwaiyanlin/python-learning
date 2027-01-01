# Topic: Conditional Statements - Practice Exercises
# Objective: Apply conditional statements to practical problems


# Exercise 1: Grade evaluation
print("=== Exercise 1: Grade Evaluation ===")

score = int(input("Enter your score (0-100): "))

if score < 0 or score > 100:
    print("Invalid score.")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")


# Exercise 2: TOEIC goal checker
print("\n=== Exercise 2: TOEIC Goal Checker ===")

toeic_score = int(input("Enter your TOEIC score: "))
target_score = 900

if not 10 <= toeic_score <= 990 or toeic_score % 5 != 0:
    print("Invalid score.")
elif toeic_score >= target_score:
    print("Congratulations! Goal achieved.")
else:
    remaining_points = target_score - toeic_score

    print(f"You need {remaining_points} more points.")

    if toeic_score >= 800:
        print("You are close to your goal!")
    elif toeic_score >= 700:
        print("Keep improving your English!")
    else:
        print("Focus on the fundamentals.")


# Exercise 3: Scholarship eligibility
# Fictional eligibility requirements for practice
print("\n=== Exercise 3: Scholarship Eligibility ===")

gpa = float(input("Enter your GPA (0-4): "))
english_score = int(input("Enter your English test score (0-990): "))
recommendation = input("Do you have a recommendation? (yes/no): ").strip().lower()

if not 0 <= gpa <= 4:
    print("Invalid GPA.")
elif not 0 <= english_score <= 990:
    print("Invalid English score.")
elif recommendation not in ("yes", "no"):
    print("Invalid answer.")
elif gpa >= 3.0 and (english_score >= 750 or recommendation == "yes"):
    print("You are eligible for the scholarship.")
else:
    print("You are not eligible for the scholarship.")


# Exercise 4: Shopping discount calculator
print("\n=== Exercise 4: Shopping Discount Calculator ===")

price = int(input("Enter the product price in yen: "))
membership = input("Are you a member? (yes/no): ").strip().lower()

if price < 0:
    print("Invalid price.")
elif membership not in ("yes", "no"):
    print("Invalid membership.")
else:
    if membership == "yes":
        if price >= 10000:
            discount_rate = 20
        elif price >= 5000:
            discount_rate = 10
        else:
            discount_rate = 5
    else:
        discount_rate = 0

    discount = price * discount_rate // 100
    final_price = price - discount

    shipping_fee = 0 if final_price >= 5000 else 500
    total_payment = final_price + shipping_fee

    print(f"Original price: {price} yen")
    print(f"Discount rate: {discount_rate}%")
    print(f"Discount: {discount} yen")
    print(f"Shipping fee: {shipping_fee} yen")
    print(f"Total payment: {total_payment} yen")


# Exercise 5: ATM simulator
print("\n=== Exercise 5: ATM Simulator ===")

balance = 50000

print("1. Check balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")

choice = input("Select an option: ").strip()

match choice:
    case "1":
        print(f"Current balance: {balance} yen")

    case "2":
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("Deposit successful.")
            print(f"New balance: {balance} yen")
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
            print(f"Remaining balance: {balance} yen")

    case "4":
        print("Thank you for using the ATM.")

    case _:
        print("Invalid option.")