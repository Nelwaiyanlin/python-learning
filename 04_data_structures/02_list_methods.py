# Topic: List Methods
# Objective: Learn how to manipulate lists using built-in methods
# and apply them to practical programming problems.


# Example 1: Append an element
print("=== Example 1: Append ===")

fruits = ["Apple", "Banana", "Orange"]

print(f"Before: {fruits}")

fruits.append("Mango")

print(f"After: {fruits}")


# Example 2: Extend a list
print("\n=== Example 2: Extend ===")

languages = ["Python", "JavaScript"]
new_languages = ["Java", "C++", "Go"]

languages.extend(new_languages)

print(languages)


# Example 3: Insert an element
print("\n=== Example 3: Insert ===")

numbers = [10, 20, 40, 50]

numbers.insert(2, 30)

print(numbers)


# Example 4: Remove an element
print("\n=== Example 4: Remove ===")

fruits = ["Apple", "Banana", "Orange", "Banana"]

fruits.remove("Banana")

print(fruits)


# Example 5: Pop an element
print("\n=== Example 5: Pop ===")

numbers = [10, 20, 30, 40, 50]

removed_item = numbers.pop()

print(f"Removed item: {removed_item}")
print(f"Remaining list: {numbers}")

removed_item = numbers.pop(1)

print(f"Removed item: {removed_item}")
print(f"Remaining list: {numbers}")


# Example 6: Clear a list
print("\n=== Example 6: Clear ===")

numbers = [1, 2, 3, 4, 5]

print(f"Before: {numbers}")

numbers.clear()

print(f"After: {numbers}")


# Example 7: Find an element's index
print("\n=== Example 7: Index ===")

languages = ["Python", "Java", "C++", "JavaScript"]

target = "C++"

if target in languages:
    position = languages.index(target)
    print(f"{target} is at index {position}.")
else:
    print("Language not found.")


# Example 8: Count occurrences
print("\n=== Example 8: Count ===")

numbers = [1, 2, 3, 2, 4, 2, 5, 2, 6]

count = numbers.count(2)

print(f"Number 2 appears {count} times.")


# Example 9: Sort in ascending order
print("\n=== Example 9: Ascending Order ===")

numbers = [45, 12, 89, 34, 67, 23]

print(f"Before: {numbers}")

numbers.sort()

print(f"After: {numbers}")


# Example 10: Sort in descending order
print("\n=== Example 10: Descending Order ===")

numbers = [45, 12, 89, 34, 67, 23]

numbers.sort(reverse=True)

print(numbers)


# Example 11: Reverse a list
print("\n=== Example 11: Reverse ===")

numbers = [10, 20, 30, 40, 50]

numbers.reverse()

print(numbers)


# Example 12: Copy a list
print("\n=== Example 12: Copy ===")

original = [10, 20, 30]
copied = original.copy()

copied.append(40)

print(f"Original list: {original}")
print(f"Copied list: {copied}")


# Example 13: Append vs Extend
print("\n=== Example 13: Append vs Extend ===")

list_a = [1, 2, 3]
list_b = [1, 2, 3]

list_a.append([4, 5])
list_b.extend([4, 5])

print(f"Append result: {list_a}")
print(f"Extend result: {list_b}")


# Example 14: Sort vs Sorted
print("\n=== Example 14: Sort vs Sorted ===")

numbers = [50, 10, 40, 20, 30]

sorted_numbers = sorted(numbers)

print(f"Original list: {numbers}")
print(f"Sorted copy: {sorted_numbers}")

numbers.sort()

print(f"Modified original list: {numbers}")


# Example 15: Stack simulation
print("\n=== Example 15: Stack Simulation ===")

stack = []

stack.append("Book A")
stack.append("Book B")
stack.append("Book C")

print(f"Current stack: {stack}")

while stack:
    removed_book = stack.pop()
    print(f"Removed: {removed_book}")

print("Stack is empty.")


# Example 16: Remove duplicate values
print("\n=== Example 16: Remove Duplicates ===")

numbers = [1, 2, 2, 3, 4, 4, 5, 5, 6]
unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print(f"Original list: {numbers}")
print(f"Unique numbers: {unique_numbers}")


# Example 17: Student score ranking
print("\n=== Example 17: Student Score Ranking ===")

scores = [85, 92, 78, 88, 95, 67, 90]

ranking = scores.copy()
ranking.sort(reverse=True)

for rank, score in enumerate(ranking, start=1):
    print(f"Rank {rank}: {score} points")

print(f"\nHighest score: {max(scores)}")
print(f"Lowest score: {min(scores)}")
print(f"Average score: {sum(scores) / len(scores):.2f}")


# Example 18: Shopping cart management
print("\n=== Example 18: Shopping Cart ===")

cart = []

cart.append("Laptop")
cart.append("Mouse")
cart.append("Keyboard")

print(f"Shopping cart: {cart}")

cart.remove("Mouse")

print(f"After removing Mouse: {cart}")

cart.insert(0, "Monitor")

print(f"After adding Monitor: {cart}")
print(f"Total items: {len(cart)}")


# Example 19: Study task management
print("\n=== Example 19: Study Task Management ===")

tasks = [
    "Study Python",
    "Practice TOEIC",
    "Learn Git",
    "Solve algorithm problems"
]

completed_tasks = []

print("Today's tasks:")

for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")

completed_tasks.append(tasks.pop(0))
completed_tasks.append(tasks.pop(0))

print("\nCompleted tasks:")

for task in completed_tasks:
    print(f"- {task}")

print("\nRemaining tasks:")

for task in tasks:
    print(f"- {task}")


# Example 20: Interactive to-do list
print("\n=== Example 20: To-Do List Application ===")

tasks = []

while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Clear all tasks")
    print("5. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            task = input("Enter a task: ").strip()

            if not task:
                print("Task cannot be empty.")
                continue

            if task in tasks:
                print("Task already exists.")
                continue

            tasks.append(task)
            print("Task added successfully.")

        case "2":
            if not tasks:
                print("No tasks available.")
                continue

            print("\n--- Current Tasks ---")

            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

        case "3":
            if not tasks:
                print("No tasks to remove.")
                continue

            task_number = input("Enter task number: ").strip()

            if not task_number.isdecimal():
                print("Please enter a valid number.")
                continue

            index = int(task_number) - 1

            if 0 <= index < len(tasks):
                removed_task = tasks.pop(index)
                print(f"Removed: {removed_task}")
            else:
                print("Invalid task number.")

        case "4":
            tasks.clear()
            print("All tasks have been cleared.")

        case "5":
            print("Goodbye!")
            break

        case _:
            print("Invalid option. Please try again.")