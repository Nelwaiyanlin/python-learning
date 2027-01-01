# Topic: Ternary Operator
# Objective: Learn how to write concise conditional expressions

# Syntax:
# value_if_true if condition else value_if_false


# Example 1: Pass or fail
score = int(input("Enter your exam score: "))

result = "Pass" if score >= 60 else "Fail"

print(f"Result: {result}")


# Example 2: Even or odd
number = int(input("\nEnter an integer: "))

result = "Even" if number % 2 == 0 else "Odd"

print(f"The number is {result}.")


# Example 3: Find the larger number
a = int(input("\nEnter the first number: "))
b = int(input("Enter the second number: "))

maximum = a if a >= b else b

print(f"Maximum value: {maximum}")


# Example 4: TOEIC goal checker
toeic_score = int(input("\nEnter your TOEIC score: "))
target_score = 900

status = "Goal achieved" if toeic_score >= target_score else "Keep studying"

remaining_points = (
    target_score - toeic_score
    if toeic_score < target_score
    else 0
)

print(f"Status: {status}")
print(f"Remaining points: {remaining_points}")


# Example 5: Membership discount
price = int(input("\nEnter the product price in yen: "))
membership = input("Are you a member? (yes/no): ").strip().lower()

if price >= 0 and membership in ("yes", "no"):
    discount_rate = 0.10 if membership == "yes" else 0
    discount = int(price * discount_rate)
    final_price = price - discount

    print(f"Discount: {discount} yen")
    print(f"Final price: {final_price} yen")
else:
    print("Invalid input.")


# Example 6: Daily study goal
study_hours = float(input("\nEnter your study hours: "))
daily_goal = 2

message = "Goal achieved!" if study_hours >= daily_goal else "Keep going!"

print(message)


# Example 7: Free shipping calculator
order_total = int(input("\nEnter your order total in yen: "))

if order_total >= 0:
    shipping_fee = 0 if order_total >= 5000 else 500
    total_payment = order_total + shipping_fee

    print(f"Shipping fee: {shipping_fee} yen")
    print(f"Total payment: {total_payment} yen")
else:
    print("Invalid order total.")