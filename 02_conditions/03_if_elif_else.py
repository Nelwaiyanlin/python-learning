# Topic: If-Elif-Else Statements
# Objective: Handle multiple conditions using branching

# Example 1: Grade calculator
score = int(input("Enter your exam score: "))

if score < 0 or score > 100:
    print("Invalid score.")
elif score >= 90:
    print("Grade: S")
elif score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
else:
    print("Grade: D")


# Example 2: Number classification
number = int(input("\nEnter an integer: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


# Example 3: Temperature checker
temperature = float(input("\nEnter temperature: "))

if temperature >= 35:
    print("Extremely hot")
elif temperature >= 30:
    print("Hot")
elif temperature >= 20:
    print("Warm")
elif temperature >= 10:
    print("Cool")
else:
    print("Cold")


# Example 4: TOEIC progress tracker
toeic_score = int(input("\nEnter your TOEIC score: "))

if toeic_score < 10 or toeic_score > 990:
    print("Invalid score.")
elif toeic_score >= 900:
    print("Target achieved!")
elif toeic_score >= 800:
    print("You are getting closer to your goal.")
elif toeic_score >= 700:
    print("Keep practicing to reach 800.")
else:
    print("Focus on building your foundation.")


# Example 5: Shopping discount calculator
price = int(input("\nEnter the total price: "))

if price < 0:
    print("Invalid price.")
else:
    if price >= 10000:
        discount_rate = 0.20
    elif price >= 5000:
        discount_rate = 0.10
    elif price >= 3000:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = int(price * discount_rate)
    final_price = price - discount

    print(f"Discount: {discount} yen")
    print(f"Final price: {final_price} yen")