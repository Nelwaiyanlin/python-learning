# Topic: Data Structures - Practice Exercises
# Objective: Apply lists, tuples, sets, dictionaries,
# comprehensions, and sorting to practical problems.


# Exercise 1: Remove duplicate values
print("=== Exercise 1: Duplicate Removal ===")

numbers = [10, 20, 30, 10, 40, 20, 50, 60, 30, 70]

unique_numbers = sorted(set(numbers))

duplicate_count = len(numbers) - len(unique_numbers)

print(f"Original numbers: {numbers}")
print(f"Unique numbers: {unique_numbers}")
print(f"Duplicates removed: {duplicate_count}")


# Exercise 2: Word frequency analysis
print("\n=== Exercise 2: Word Frequency Analysis ===")

sentence = (
    "Python is powerful and Python is simple "
    "and programming is fun"
)

words = sentence.lower().split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

ranking = sorted(
    word_count.items(),
    key=lambda item: (-item[1], item[0])
)

for word, count in ranking:
    print(f"{word}: {count}")

print(f"Total words: {len(words)}")
print(f"Unique words: {len(word_count)}")


# Exercise 3: Student ranking system
print("\n=== Exercise 3: Student Ranking System ===")

students = [
    {"name": "Wai", "scores": [85, 90, 78]},
    {"name": "Alice", "scores": [92, 88, 95]},
    {"name": "John", "scores": [70, 75, 80]},
    {"name": "David", "scores": [55, 60, 50]},
    {"name": "Emma", "scores": [98, 95, 92]}
]

for student in students:
    scores = student["scores"]
    student["average"] = sum(scores) / len(scores)

ranking = sorted(
    students,
    key=lambda student: student["average"],
    reverse=True
)

for rank, student in enumerate(ranking, start=1):
    average = student["average"]
    status = "Pass" if average >= 60 else "Fail"

    print(
        f"{rank}. {student['name']} - "
        f"Average: {average:.2f} - {status}"
    )

passing_students = [
    student["name"]
    for student in students
    if student["average"] >= 60
]

print(f"\nPassing students: {passing_students}")
print(f"Total passed: {len(passing_students)}")


# Exercise 4: TOEIC progress analysis
print("\n=== Exercise 4: TOEIC Progress Analysis ===")

# Sample test records
toeic_records = [
    {"test": 1, "listening": 300, "reading": 250},
    {"test": 2, "listening": 350, "reading": 280},
    {"test": 3, "listening": 390, "reading": 310},
    {"test": 4, "listening": 410, "reading": 340},
    {"test": 5, "listening": 430, "reading": 340}
]

target_score = 900

for record in toeic_records:
    record["total"] = record["listening"] + record["reading"]

    print(
        f"Test {record['test']}: "
        f"{record['total']} points"
    )

all_scores = [record["total"] for record in toeic_records]

highest_score = max(all_scores)
average_score = sum(all_scores) / len(all_scores)
improvement = all_scores[-1] - all_scores[0]
remaining_points = max(0, target_score - all_scores[-1])

print(f"\nHighest score: {highest_score}")
print(f"Average score: {average_score:.2f}")
print(f"Total improvement: {improvement} points")
print(f"Target score: {target_score}")
print(f"Remaining points: {remaining_points}")


# Exercise 5: Product filtering system
print("\n=== Exercise 5: Product Filtering System ===")

products = [
    {"name": "Laptop", "price": 120000, "stock": 5},
    {"name": "Mouse", "price": 3000, "stock": 10},
    {"name": "Keyboard", "price": 8000, "stock": 0},
    {"name": "Monitor", "price": 25000, "stock": 3},
    {"name": "Headphones", "price": 15000, "stock": 8},
    {"name": "USB Cable", "price": 1000, "stock": 20}
]

budget = 20000

available_products = [
    product for product in products
    if product["price"] <= budget and product["stock"] > 0
]

available_products.sort(
    key=lambda product: product["price"]
)

print(f"Budget: {budget:,} yen")

for product in available_products:
    print(
        f"{product['name']} - "
        f"{product['price']:,} yen - "
        f"Stock: {product['stock']}"
    )

print(f"Available products: {len(available_products)}")


# Exercise 6: Monthly budget analysis
print("\n=== Exercise 6: Monthly Budget Analysis ===")

monthly_income = 150000

expenses = {
    "Rent": 50000,
    "Food": 30000,
    "Transportation": 8000,
    "Utilities": 10000,
    "Entertainment": 5000,
    "Others": 7000
}

total_expenses = sum(expenses.values())
savings = monthly_income - total_expenses
savings_rate = savings / monthly_income * 100

expense_ranking = sorted(
    expenses.items(),
    key=lambda item: item[1],
    reverse=True
)

print("--- Expense Ranking ---")

for rank, (category, amount) in enumerate(
    expense_ranking, start=1
):
    percentage = amount / monthly_income * 100

    print(
        f"{rank}. {category}: "
        f"{amount:,} yen ({percentage:.1f}%)"
    )

print(f"\nMonthly income: {monthly_income:,} yen")
print(f"Total expenses: {total_expenses:,} yen")
print(f"Monthly savings: {savings:,} yen")
print(f"Savings rate: {savings_rate:.2f}%")
print(f"Estimated annual savings: {savings * 12:,} yen")


# Exercise 7: Software engineering skill gap analysis
print("\n=== Exercise 7: Skill Gap Analysis ===")

# Sample skills and fictional job requirements
current_skills = {
    "Python",
    "HTML",
    "CSS",
    "Git",
    "GitHub"
}

required_skills = {
    "Python",
    "JavaScript",
    "Git",
    "GitHub",
    "SQL",
    "Linux",
    "Docker",
    "AWS"
}

matched_skills = current_skills & required_skills
missing_skills = required_skills - current_skills
additional_skills = current_skills - required_skills

match_rate = len(matched_skills) / len(required_skills) * 100

print(f"Matched skills: {sorted(matched_skills)}")
print(f"Missing skills: {sorted(missing_skills)}")
print(f"Additional skills: {sorted(additional_skills)}")
print(f"Skill match rate: {match_rate:.2f}%")

print("\n--- Skills to Learn ---")

for index, skill in enumerate(sorted(missing_skills), start=1):
    print(f"{index}. {skill}")


# Exercise 8: Japan travel tracker
print("\n=== Exercise 8: Japan Travel Tracker ===")

prefectures = (
    "Hokkaido", "Aomori", "Iwate", "Miyagi",
    "Akita", "Yamagata", "Fukushima",
    "Ibaraki", "Tochigi", "Gunma", "Saitama",
    "Chiba", "Tokyo", "Kanagawa",
    "Niigata", "Toyama", "Ishikawa", "Fukui",
    "Yamanashi", "Nagano", "Gifu", "Shizuoka",
    "Aichi", "Mie", "Shiga", "Kyoto",
    "Osaka", "Hyogo", "Nara", "Wakayama",
    "Tottori", "Shimane", "Okayama", "Hiroshima",
    "Yamaguchi", "Tokushima", "Kagawa", "Ehime",
    "Kochi", "Fukuoka", "Saga", "Nagasaki",
    "Kumamoto", "Oita", "Miyazaki", "Kagoshima",
    "Okinawa"
)

# Sample travel records
visited = {"Tokyo", "Saitama", "Kyoto", "Osaka"}

while True:
    print("\n--- Japan Travel Tracker ---")
    print("1. Show all prefectures")
    print("2. Add visited prefecture")
    print("3. Show visited prefectures")
    print("4. Show remaining prefectures")
    print("5. Show travel progress")
    print("6. Remove visited prefecture")
    print("7. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            print("\n--- All 47 Prefectures ---")

            for index, prefecture in enumerate(
                prefectures, start=1
            ):
                status = (
                    "Visited"
                    if prefecture in visited
                    else "Not visited"
                )

                print(f"{index}. {prefecture} - {status}")

        case "2":
            prefecture = input(
                "Enter prefecture name: "
            ).strip().title()

            if prefecture not in prefectures:
                print("Invalid prefecture.")
                continue

            if prefecture in visited:
                print("Already visited.")
                continue

            visited.add(prefecture)

            print(f"{prefecture} added successfully.")

        case "3":
            print("\n--- Visited Prefectures ---")

            for index, prefecture in enumerate(
                sorted(visited), start=1
            ):
                print(f"{index}. {prefecture}")

            print(f"Total visited: {len(visited)}")

        case "4":
            remaining = set(prefectures) - visited

            print("\n--- Remaining Prefectures ---")

            for index, prefecture in enumerate(
                sorted(remaining), start=1
            ):
                print(f"{index}. {prefecture}")

            print(f"Remaining: {len(remaining)}")

        case "5":
            total = len(prefectures)
            completed = len(visited)
            remaining_count = total - completed
            progress = completed / total * 100

            print("\n--- Travel Progress ---")
            print(f"Visited: {completed}/{total}")
            print(f"Remaining: {remaining_count}")
            print(f"Progress: {progress:.2f}%")

            if completed == total:
                print("Congratulations!")
                print("You have visited all 47 prefectures!")

        case "6":
            prefecture = input(
                "Enter prefecture name: "
            ).strip().title()

            if prefecture in visited:
                visited.remove(prefecture)
                print(f"{prefecture} removed successfully.")
            else:
                print("Prefecture not found in visited records.")

        case "7":
            print("Travel tracker closed.")
            break

        case _:
            print("Invalid option. Please try again.")

print("\nAll exercises completed!")