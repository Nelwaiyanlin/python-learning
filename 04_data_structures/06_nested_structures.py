# Topic: Nested Data Structures
# Objective: Understand how to combine lists, tuples, sets,
# and dictionaries to manage complex data in Python.


# Example 1: Nested lists
print("=== Example 1: Nested Lists ===")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix)
print(f"First row: {matrix[0]}")
print(f"Second row: {matrix[1]}")
print(f"Third row: {matrix[2]}")


# Example 2: Access nested elements
print("\n=== Example 2: Access Nested Elements ===")

print(f"First element: {matrix[0][0]}")
print(f"Center element: {matrix[1][1]}")
print(f"Last element: {matrix[-1][-1]}")


# Example 3: Modify nested elements
print("\n=== Example 3: Modify Nested Elements ===")

matrix[1][1] = 100

print(matrix)


# Example 4: Iterate over a matrix
print("\n=== Example 4: Matrix Iteration ===")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()


# Example 5: Calculate matrix sum
print("\n=== Example 5: Matrix Sum ===")

total = 0

for row in matrix:
    for value in row:
        total += value

print(f"Total sum: {total}")


# Example 6: Calculate row sums
print("\n=== Example 6: Row Sums ===")

for index, row in enumerate(matrix, start=1):
    print(f"Row {index}: {sum(row)}")


# Example 7: Calculate column sums
print("\n=== Example 7: Column Sums ===")

for index, column in enumerate(zip(*matrix), start=1):
    print(f"Column {index}: {sum(column)}")


# Example 8: List of tuples
print("\n=== Example 8: List of Tuples ===")

students = [
    ("Wai", 85),
    ("Alice", 92),
    ("John", 78),
    ("David", 88)
]

for name, score in students:
    print(f"{name}: {score} points")


# Example 9: List of dictionaries
print("\n=== Example 9: List of Dictionaries ===")

students = [
    {
        "name": "Wai",
        "age": 24,
        "score": 85
    },
    {
        "name": "Alice",
        "age": 22,
        "score": 92
    },
    {
        "name": "John",
        "age": 21,
        "score": 78
    }
]

for student in students:
    print(
        f"Name: {student['name']}, "
        f"Age: {student['age']}, "
        f"Score: {student['score']}"
    )


# Example 10: Dictionary of lists
print("\n=== Example 10: Dictionary of Lists ===")

student_scores = {
    "Wai": [85, 90, 78],
    "Alice": [92, 88, 95],
    "John": [70, 75, 80]
}

for name, scores in student_scores.items():
    average = sum(scores) / len(scores)

    print(f"{name}: {average:.2f}")


# Example 11: Dictionary of dictionaries
print("\n=== Example 11: Nested Dictionaries ===")

employees = {
    "E001": {
        "name": "Wai",
        "department": "Engineering",
        "salary": 300000
    },
    "E002": {
        "name": "Alice",
        "department": "Design",
        "salary": 280000
    },
    "E003": {
        "name": "John",
        "department": "Marketing",
        "salary": 270000
    }
}

for employee_id, information in employees.items():
    print(f"\nEmployee ID: {employee_id}")

    for key, value in information.items():
        print(f"{key}: {value}")


# Example 12: Dictionary of sets
print("\n=== Example 12: Dictionary of Sets ===")

developer_skills = {
    "Wai": {"Python", "HTML", "CSS", "Git"},
    "Alice": {"Python", "JavaScript", "Git"},
    "John": {"Java", "Python", "SQL"}
}

common_skills = (
    developer_skills["Wai"]
    & developer_skills["Alice"]
    & developer_skills["John"]
)

print(f"Common skills: {sorted(common_skills)}")


# Example 13: Student grade management
print("\n=== Example 13: Student Grade Management ===")

students = [
    {
        "name": "Wai",
        "scores": {
            "Python": 90,
            "English": 85,
            "Mathematics": 80
        }
    },
    {
        "name": "Alice",
        "scores": {
            "Python": 95,
            "English": 92,
            "Mathematics": 88
        }
    },
    {
        "name": "John",
        "scores": {
            "Python": 70,
            "English": 65,
            "Mathematics": 75
        }
    }
]

for student in students:
    scores = student["scores"]
    average = sum(scores.values()) / len(scores)

    print(f"\nStudent: {student['name']}")

    for subject, score in scores.items():
        print(f"{subject}: {score}")

    print(f"Average: {average:.2f}")


# Example 14: Shopping cart system
print("\n=== Example 14: Shopping Cart System ===")

cart = [
    {
        "product": "Laptop",
        "price": 120000,
        "quantity": 1
    },
    {
        "product": "Mouse",
        "price": 3000,
        "quantity": 2
    },
    {
        "product": "Keyboard",
        "price": 8000,
        "quantity": 1
    }
]

total_price = 0

for item in cart:
    subtotal = item["price"] * item["quantity"]
    total_price += subtotal

    print(f"{item['product']}: {subtotal:,} yen")

print(f"Total price: {total_price:,} yen")


# Example 15: Weekly study tracker
print("\n=== Example 15: Weekly Study Tracker ===")

study_records = {
    "Monday": {"Python": 60, "TOEIC": 30},
    "Tuesday": {"Python": 90, "TOEIC": 60},
    "Wednesday": {"Python": 45, "TOEIC": 45},
    "Thursday": {"Python": 60, "TOEIC": 60},
    "Friday": {"Python": 120, "TOEIC": 30},
    "Saturday": {"Python": 90, "TOEIC": 90},
    "Sunday": {"Python": 60, "TOEIC": 120}
}

weekly_total = 0
subject_totals = {}

for day, subjects in study_records.items():
    daily_total = sum(subjects.values())
    weekly_total += daily_total

    print(f"{day}: {daily_total} minutes")

    for subject, minutes in subjects.items():
        subject_totals[subject] = (
            subject_totals.get(subject, 0) + minutes
        )

print("\n--- Subject Summary ---")

for subject, minutes in subject_totals.items():
    print(f"{subject}: {minutes} minutes")

print(f"Weekly total: {weekly_total / 60:.2f} hours")


# Example 16: TOEIC progress analysis
print("\n=== Example 16: TOEIC Progress Analysis ===")

# Sample test records
toeic_records = [
    {
        "test": 1,
        "listening": 350,
        "reading": 280
    },
    {
        "test": 2,
        "listening": 390,
        "reading": 310
    },
    {
        "test": 3,
        "listening": 430,
        "reading": 340
    }
]

target_score = 900

for record in toeic_records:
    total = record["listening"] + record["reading"]
    remaining = max(0, target_score - total)

    print(f"\nTest {record['test']}")
    print(f"Listening: {record['listening']}")
    print(f"Reading: {record['reading']}")
    print(f"Total: {total}")
    print(f"Points needed: {remaining}")


# Example 17: User profile data
print("\n=== Example 17: User Profile Data ===")

user = {
    "username": "Nelwaiyanlin",
    "profile": {
        "country": "Myanmar",
        "location": "Japan",
        "education": {
            "university": "Nippon Institute of Technology",
            "major": "Information Technology and Media Design"
        }
    },
    "skills": ["Python", "HTML", "CSS", "Git"],
    "goals": {
        "career": "Software Engineer",
        "toeic": 900
    }
}

print(f"Username: {user['username']}")
print(f"Country: {user['profile']['country']}")
print(f"University: {user['profile']['education']['university']}")
print(f"Career goal: {user['goals']['career']}")
print(f"TOEIC goal: {user['goals']['toeic']}")

print("\nSkills:")

for skill in user["skills"]:
    print(f"- {skill}")


# Example 18: Interactive student management system
print("\n=== Example 18: Student Management System ===")

students = {}

while True:
    print("\n--- Student Management Menu ---")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Update score")
    print("5. Delete student")
    print("6. Calculate class average")
    print("7. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            student_id = input("Enter student ID: ").strip()

            if not student_id:
                print("Student ID cannot be empty.")
                continue

            if student_id in students:
                print("Student ID already exists.")
                continue

            name = input("Enter student name: ").strip()

            if not name:
                print("Name cannot be empty.")
                continue

            score = input("Enter score (0-100): ").strip()

            if not score.isdecimal() or not 0 <= int(score) <= 100:
                print("Invalid score.")
                continue

            students[student_id] = {
                "name": name,
                "score": int(score)
            }

            print("Student added successfully.")

        case "2":
            if not students:
                print("No students registered.")
                continue

            print("\n--- Student List ---")

            for student_id, info in students.items():
                print(
                    f"ID: {student_id} | "
                    f"Name: {info['name']} | "
                    f"Score: {info['score']}"
                )

        case "3":
            student_id = input("Enter student ID: ").strip()

            if student_id in students:
                info = students[student_id]

                print(f"Name: {info['name']}")
                print(f"Score: {info['score']}")
            else:
                print("Student not found.")

        case "4":
            student_id = input("Enter student ID: ").strip()

            if student_id not in students:
                print("Student not found.")
                continue

            score = input("Enter new score: ").strip()

            if not score.isdecimal() or not 0 <= int(score) <= 100:
                print("Invalid score.")
                continue

            students[student_id]["score"] = int(score)

            print("Score updated successfully.")

        case "5":
            student_id = input("Enter student ID: ").strip()

            if student_id in students:
                del students[student_id]
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        case "6":
            if not students:
                print("No students registered.")
                continue

            total_score = 0

            for info in students.values():
                total_score += info["score"]

            average = total_score / len(students)

            print(f"Class average: {average:.2f}")

        case "7":
            print("Student management system closed.")
            break

        case _:
            print("Invalid option.")