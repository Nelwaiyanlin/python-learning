# Topic: Instance Methods
# Objective: Understand instance methods, state management,
# method interaction, object interaction, and method chaining.


# Example 1: Basic instance method
print("=== Example 1: Basic Instance Method ===")


class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}.")


person = Person("Wai Yan")

person.greet()


# Example 2: Method with parameters
print("\n=== Example 2: Method Parameters ===")


class Messenger:
    def __init__(self, username):
        self.username = username

    def send_message(self, message):
        print(f"{self.username}: {message}")


user = Messenger("Wai")

user.send_message("Hello, Python!")
user.send_message("I am learning OOP.")


# Example 3: Method with a return value
print("\n=== Example 3: Return Values ===")


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)


rectangle = Rectangle(10, 5)

print(f"Area: {rectangle.calculate_area()}")
print(f"Perimeter: {rectangle.calculate_perimeter()}")


# Example 4: Modify instance attributes
print("\n=== Example 4: Modify Attributes ===")


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def celebrate_birthday(self):
        self.age += 1

    def display_info(self):
        print(f"{self.name} is {self.age} years old.")


student = Student("Wai Yan", 24)

student.display_info()
student.celebrate_birthday()
student.display_info()


# Example 5: Multiple independent objects
print("\n=== Example 5: Independent Objects ===")


class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def reset(self):
        self.count = 0

    def get_count(self):
        return self.count


counter1 = Counter()
counter2 = Counter()

counter1.increment()
counter1.increment()
counter1.increment()

counter2.increment()

print(f"Counter 1: {counter1.get_count()}")
print(f"Counter 2: {counter2.get_count()}")

counter1.reset()

print(f"Counter 1 after reset: {counter1.get_count()}")


# Example 6: Calling another instance method
print("\n=== Example 6: Method Interaction ===")


class Exam:
    def __init__(self, score):
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def get_result(self):
        if self.is_passed():
            return "Pass"

        return "Fail"

    def display_result(self):
        print(f"Score: {self.score}")
        print(f"Result: {self.get_result()}")


exam = Exam(85)

exam.display_result()


# Example 7: Method with default arguments
print("\n=== Example 7: Default Arguments ===")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def calculate_discount(self, percent=10):
        if not 0 <= percent <= 100:
            raise ValueError("Invalid discount percentage.")

        return self.price * percent // 100

    def final_price(self, percent=10):
        return self.price - self.calculate_discount(percent)


product = Product("Keyboard", 10000)

print(f"Original price: {product.price:,} yen")
print(f"10% discount: {product.final_price():,} yen")
print(f"20% discount: {product.final_price(20):,} yen")


# Example 8: Bank account management
print("\n=== Example 8: Bank Account ===")


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Invalid initial balance.")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False

        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        return True

    def display_balance(self):
        print(f"{self.owner}: {self.balance:,} yen")


account = BankAccount("Wai Yan", 50000)

account.deposit(20000)
account.withdraw(15000)
account.display_balance()


# Example 9: Method chaining
print("\n=== Example 9: Method Chaining ===")


class TextProcessor:
    def __init__(self, text):
        self.text = text

    def remove_spaces(self):
        self.text = self.text.strip()
        return self

    def uppercase(self):
        self.text = self.text.upper()
        return self

    def replace_text(self, old, new):
        self.text = self.text.replace(old, new)
        return self

    def get_text(self):
        return self.text


processor = TextProcessor("  hello python  ")

result = (
    processor
    .remove_spaces()
    .uppercase()
    .replace_text("PYTHON", "WORLD")
    .get_text()
)

print(result)


# Example 10: Shopping cart
print("\n=== Example 10: Shopping Cart ===")


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, price):
        if price < 0:
            return False

        self.items[name] = price
        return True

    def remove_item(self, name):
        if name not in self.items:
            return False

        del self.items[name]
        return True

    def calculate_total(self):
        return sum(self.items.values())

    def display_cart(self):
        print("--- Shopping Cart ---")

        for name, price in self.items.items():
            print(f"{name}: {price:,} yen")

        print(f"Total: {self.calculate_total():,} yen")


cart = ShoppingCart()

cart.add_item("Laptop", 120000)
cart.add_item("Mouse", 3000)
cart.add_item("Keyboard", 8000)

cart.remove_item("Mouse")

cart.display_cart()


# Example 11: Student grade analyzer
print("\n=== Example 11: Student Grade Analyzer ===")


class StudentRecord:
    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, subject, score):
        if not 0 <= score <= 100:
            return False

        self.scores[subject] = score
        return True

    def calculate_average(self):
        if not self.scores:
            return None

        return sum(self.scores.values()) / len(self.scores)

    def get_grade(self):
        average = self.calculate_average()

        if average is None:
            return "No grade"

        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 60:
            return "D"

        return "F"

    def display_report(self):
        print(f"Student: {self.name}")

        for subject, score in self.scores.items():
            print(f"{subject}: {score}")

        average = self.calculate_average()

        if average is not None:
            print(f"Average: {average:.2f}")

        print(f"Grade: {self.get_grade()}")


student = StudentRecord("Wai Yan")

student.add_score("Python", 95)
student.add_score("English", 85)
student.add_score("Mathematics", 90)

student.display_report()


# Example 12: TOEIC tracker
print("\n=== Example 12: TOEIC Tracker ===")


class ToeicTracker:
    def __init__(self, target=900):
        self.target = target
        self.records = []

    def add_score(self, listening, reading):
        self.records.append(listening + reading)

    def get_best_score(self):
        return max(self.records, default=0)

    def remaining_points(self):
        return max(0, self.target - self.get_best_score())

    def is_achieved(self):
        return self.get_best_score() >= self.target

    def display_progress(self):
        print(f"Tests taken: {len(self.records)}")
        print(f"Best score: {self.get_best_score()}")
        print(f"Target: {self.target}")
        print(f"Remaining: {self.remaining_points()}")
        print(f"Goal achieved: {self.is_achieved()}")


tracker = ToeicTracker(900)

tracker.add_score(350, 280)
tracker.add_score(390, 310)
tracker.add_score(430, 340)

tracker.display_progress()


# Example 13: Object interaction
print("\n=== Example 13: Object Interaction ===")


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack_power = attack_power

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp = max(0, self.hp - max(0, damage))

    def attack(self, target):
        if not self.is_alive() or not target.is_alive():
            return

        target.take_damage(self.attack_power)

        print(f"{self.name} attacks {target.name}!")

    def heal(self, amount):
        if amount > 0 and self.is_alive():
            self.hp = min(self.max_hp, self.hp + amount)

    def display_status(self):
        print(f"{self.name}: {self.hp}/{self.max_hp} HP")


knight = Character("Knight", 100, 25)
wizard = Character("Wizard", 80, 30)

knight.attack(wizard)
wizard.attack(knight)

knight.heal(10)

knight.display_status()
wizard.display_status()


# Example 14: Interactive study management application
print("\n=== Example 14: Study Management Application ===")


class StudyTracker:
    def __init__(self, name, weekly_goal=840):
        self.name = name
        self.weekly_goal = weekly_goal
        self.records = []

    def add_record(self, subject, minutes):
        if not subject or minutes <= 0:
            return False

        self.records.append({
            "subject": subject,
            "minutes": minutes
        })

        return True

    def remove_record(self, index):
        if not 0 <= index < len(self.records):
            return False

        self.records.pop(index)
        return True

    def total_minutes(self):
        return sum(
            record["minutes"]
            for record in self.records
        )

    def average_minutes(self):
        if not self.records:
            return 0

        return self.total_minutes() / len(self.records)

    def remaining_minutes(self):
        return max(0, self.weekly_goal - self.total_minutes())

    def progress_percentage(self):
        return self.total_minutes() / self.weekly_goal * 100

    def is_goal_achieved(self):
        return self.total_minutes() >= self.weekly_goal

    def display_records(self):
        if not self.records:
            print("No study records available.")
            return

        print("\n--- Study Records ---")

        for index, record in enumerate(self.records, start=1):
            print(
                f"{index}. {record['subject']} - "
                f"{record['minutes']} minutes"
            )

    def display_statistics(self):
        print("\n--- Study Statistics ---")
        print(f"Student: {self.name}")
        print(f"Total sessions: {len(self.records)}")
        print(f"Total minutes: {self.total_minutes()}")
        print(f"Total hours: {self.total_minutes() / 60:.2f}")
        print(f"Average session: {self.average_minutes():.2f} minutes")
        print(f"Weekly goal: {self.weekly_goal} minutes")
        print(f"Remaining: {self.remaining_minutes()} minutes")
        print(f"Progress: {self.progress_percentage():.2f}%")

        if self.is_goal_achieved():
            print("Weekly goal achieved!")
        else:
            print("Keep studying!")

    def display_ranking(self):
        if not self.records:
            print("No study records available.")
            return

        totals = {}

        for record in self.records:
            subject = record["subject"]
            minutes = record["minutes"]

            totals[subject] = totals.get(subject, 0) + minutes

        ranking = sorted(
            totals.items(),
            key=lambda item: (-item[1], item[0])
        )

        print("\n--- Subject Ranking ---")

        for rank, (subject, minutes) in enumerate(ranking, start=1):
            print(f"{rank}. {subject}: {minutes} minutes")

    def update_goal(self, new_goal):
        if new_goal <= 0:
            return False

        self.weekly_goal = new_goal
        return True


def main():
    """Run the interactive study tracker."""
    tracker = StudyTracker("Wai Yan")

    while True:
        print("\n========== Study Tracker ==========")
        print("1. Add study record")
        print("2. View study records")
        print("3. Show statistics")
        print("4. Show subject ranking")
        print("5. Delete study record")
        print("6. Update weekly goal")
        print("7. Exit")

        choice = input("Select an option: ").strip()

        try:
            match choice:
                case "1":
                    subject = input("Subject: ").strip().upper()
                    minutes = int(input("Study minutes: "))

                    if tracker.add_record(subject, minutes):
                        print("Record added successfully.")
                    else:
                        print("Invalid study record.")

                case "2":
                    tracker.display_records()

                case "3":
                    tracker.display_statistics()

                case "4":
                    tracker.display_ranking()

                case "5":
                    tracker.display_records()

                    if not tracker.records:
                        continue

                    number = int(input("Record number: "))

                    if tracker.remove_record(number - 1):
                        print("Record deleted successfully.")
                    else:
                        print("Invalid record number.")

                case "6":
                    goal = int(input("New weekly goal in minutes: "))

                    if tracker.update_goal(goal):
                        print("Goal updated successfully.")
                    else:
                        print("Invalid goal.")

                case "7":
                    print("Study tracker closed.")
                    break

                case _:
                    print("Invalid option.")

        except ValueError:
            print("Please enter a valid integer.")


if __name__ == "__main__":
    main()