# Topic: Range Function
# Objective: Understand how to generate integer sequences using range()


# Example 1: Basic range
print("=== Example 1: Basic Range ===")

for i in range(5):
    print(i)


# Example 2: Start and stop values
print("\n=== Example 2: Start and Stop ===")

for i in range(1, 11):
    print(i)


# Example 3: Even numbers
print("\n=== Example 3: Even Numbers ===")

for i in range(2, 21, 2):
    print(i)


# Example 4: Odd numbers
print("\n=== Example 4: Odd Numbers ===")

for i in range(1, 21, 2):
    print(i)


# Example 5: Countdown
print("\n=== Example 5: Countdown ===")

for i in range(10, 0, -1):
    print(i)

print("Start!")


# Example 6: Negative numbers
print("\n=== Example 6: Negative Numbers ===")

for i in range(-5, 1):
    print(i)


# Example 7: Convert range to a list
print("\n=== Example 7: Range to List ===")

numbers = list(range(1, 11))
even_numbers = list(range(2, 21, 2))
odd_numbers = list(range(1, 21, 2))

print(f"Numbers: {numbers}")
print(f"Even numbers: {even_numbers}")
print(f"Odd numbers: {odd_numbers}")


# Example 8: Calculate the sum of even numbers
print("\n=== Example 8: Sum of Even Numbers ===")

total = 0

for i in range(2, 101, 2):
    total += i

print(f"Sum of even numbers from 1 to 100: {total}")


# Example 9: Calculate squares and cubes
print("\n=== Example 9: Squares and Cubes ===")

for i in range(1, 11):
    square = i ** 2
    cube = i ** 3

    print(f"Number: {i}, Square: {square}, Cube: {cube}")


# Example 10: Access list elements by index
print("\n=== Example 10: List Indexing ===")

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

for i in range(len(languages)):
    print(f"Index {i}: {languages[i]}")


# Example 11: Monthly savings simulator
print("\n=== Example 11: Monthly Savings ===")

monthly_savings = 20000
total_savings = 0

for month in range(1, 13):
    total_savings += monthly_savings

    print(f"Month {month}: {total_savings:,} yen")

print(f"Annual savings: {total_savings:,} yen")


# Example 12: TOEIC study plan
print("\n=== Example 12: TOEIC Study Plan ===")

daily_study_minutes = 60
total_minutes = 0

for day in range(1, 31):
    total_minutes += daily_study_minutes

    if day % 7 == 0:
        print(f"Day {day}: {total_minutes // 60} hours studied")

total_hours = total_minutes / 60

print(f"Total study time after 30 days: {total_hours:.1f} hours")