# Topic: For Loops
# Objective: Understand iteration and repetitive tasks in Python


# Example 1: Print numbers from 1 to 10
print("=== Example 1: Print Numbers ===")

for i in range(1, 11):
    print(i)


# Example 2: Repeat a message
print("\n=== Example 2: Repeat a Message ===")

for i in range(5):
    print(f"{i + 1}. Hello, Python!")


# Example 3: Iterate over a list
print("\n=== Example 3: Programming Languages ===")

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

for language in languages:
    print(f"I want to learn {language}.")


# Example 4: Iterate over a string
print("\n=== Example 4: String Iteration ===")

name = "Wai Yan"

for character in name:
    print(character)


# Example 5: Calculate the sum of numbers
print("\n=== Example 5: Sum Calculator ===")

total = 0

for number in range(1, 101):
    total += number

print(f"Sum of numbers from 1 to 100: {total}")


# Example 6: Print even and odd numbers
print("\n=== Example 6: Even and Odd Numbers ===")

for number in range(1, 11):
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


# Example 7: Multiplication table
print("\n=== Example 7: Multiplication Table ===")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# Example 8: Calculate average exam score
print("\n=== Example 8: Average Score ===")

scores = [85, 92, 78, 88, 95]
total_score = 0

for score in scores:
    total_score += score

average_score = total_score / len(scores)

print(f"Total score: {total_score}")
print(f"Average score: {average_score:.2f}")


# Example 9: Weekly study tracker
print("\n=== Example 9: Weekly Study Tracker ===")

study_hours = [2, 1.5, 3, 2.5, 1, 4, 3]
weekly_goal = 14
total_hours = 0

for hours in study_hours:
    total_hours += hours

print(f"Total study hours: {total_hours}")
print(f"Weekly goal: {weekly_goal} hours")

if total_hours >= weekly_goal:
    print("Weekly study goal achieved!")
else:
    remaining_hours = weekly_goal - total_hours
    print(f"You need {remaining_hours} more hours.")


# Example 10: Count passing and failing students
print("\n=== Example 10: Student Results ===")

student_scores = [85, 45, 72, 90, 58, 66, 40, 100]

passed = 0
failed = 0

for score in student_scores:
    if score >= 60:
        passed += 1
    else:
        failed += 1

print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Total students: {len(student_scores)}")