# Topic: Nested Loops
# Objective: Understand multiple levels of iteration in Python


# Example 1: Basic nested loops
print("=== Example 1: Basic Nested Loops ===")

for i in range(1, 4):
    for j in range(1, 4):
        print(f"i = {i}, j = {j}")


# Example 2: Multiplication table
print("\n=== Example 2: Multiplication Table ===")

for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i * j:3}", end=" ")
    print()


# Example 3: Rectangle pattern
print("\n=== Example 3: Rectangle Pattern ===")

rows = 4
columns = 6

for i in range(rows):
    for j in range(columns):
        print("*", end=" ")
    print()


# Example 4: Right triangle pattern
print("\n=== Example 4: Right Triangle ===")

height = 5

for i in range(1, height + 1):
    for j in range(i):
        print("*", end=" ")
    print()


# Example 5: Inverted triangle pattern
print("\n=== Example 5: Inverted Triangle ===")

height = 5

for i in range(height, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# Example 6: Number triangle
print("\n=== Example 6: Number Triangle ===")

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# Example 7: Pyramid pattern
print("\n=== Example 7: Pyramid Pattern ===")

height = 5

for i in range(1, height + 1):
    for j in range(height - i):
        print(" ", end="")

    for k in range(2 * i - 1):
        print("*", end="")

    print()


# Example 8: Iterate over a 2D list
print("\n=== Example 8: Two-Dimensional List ===")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()


# Example 9: Calculate the sum of a matrix
print("\n=== Example 9: Matrix Sum ===")

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

total = 0

for row in matrix:
    for value in row:
        total += value

print(f"Total sum: {total}")


# Example 10: Student score analysis
print("\n=== Example 10: Student Score Analysis ===")

students = [
    [85, 90, 78],
    [92, 88, 95],
    [70, 75, 80],
    [60, 65, 72]
]

for i in range(len(students)):
    total_score = 0

    for score in students[i]:
        total_score += score

    average = total_score / len(students[i])

    print(f"Student {i + 1}: Average = {average:.2f}")


# Example 11: Find matching pairs
print("\n=== Example 11: Matching Pairs ===")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 10

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(f"{numbers[i]} + {numbers[j]} = {target}")


# Example 12: Weekly study schedule
print("\n=== Example 12: Weekly Study Schedule ===")

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

subjects = ["Python", "TOEIC", "Algorithms"]

for day in days:
    print(f"\n{day}")

    for subject in subjects:
        print(f"- Study {subject}")


# Example 13: Nested loops with break
print("\n=== Example 13: Nested Loops with Break ===")

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

target = 50
found = False

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == target:
            print(f"Found {target} at row {i}, column {j}")
            found = True
            break

    if found:
        break

if not found:
    print("Target not found.")


# Example 14: Checkerboard pattern
print("\n=== Example 14: Checkerboard Pattern ===")

size = 8

for i in range(size):
    for j in range(size):
        if (i + j) % 2 == 0:
            print("#", end=" ")
        else:
            print(".", end=" ")
    print()