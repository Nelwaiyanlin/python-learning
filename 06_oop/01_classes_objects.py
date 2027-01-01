# Topic: Classes and Objects
# Objective: Understand the fundamentals of object-oriented
# programming, including classes, objects, attributes, and methods.


# Example 1: Create a basic class
print("=== Example 1: Basic Class ===")


class Person:
    pass


person = Person()

print(type(person))


# Example 2: Create multiple objects
print("\n=== Example 2: Multiple Objects ===")


class Student:
    pass


student1 = Student()
student2 = Student()
student3 = Student()

print(type(student1))
print(type(student2))
print(type(student3))


# Example 3: Instance attributes
print("\n=== Example 3: Instance Attributes ===")

student1.name = "Wai Yan"
student1.age = 24
student1.country = "Myanmar"

print(f"Name: {student1.name}")
print(f"Age: {student1.age}")
print(f"Country: {student1.country}")


# Example 4: Independent object attributes
print("\n=== Example 4: Independent Attributes ===")

student2.name = "Alice"
student2.age = 22
student2.country = "Japan"

student3.name = "John"
student3.age = 23
student3.country = "USA"

print(f"Student 1: {student1.name}")
print(f"Student 2: {student2.name}")
print(f"Student 3: {student3.name}")


# Example 5: Modify attributes
print("\n=== Example 5: Modify Attributes ===")

print(f"Before: {student1.age}")

student1.age = 25

print(f"After: {student1.age}")
print(f"Student 2 age: {student2.age}")


# Example 6: Define an instance method
print("\n=== Example 6: Instance Method ===")


class Greeting:
    def say_hello(self):
        print("Hello, Python!")


greeting = Greeting()

greeting.say_hello()


# Example 7: Access attributes using self
print("\n=== Example 7: Using Self ===")


class Developer:
    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I use {self.language}.")


developer = Developer()

developer.name = "Wai Yan"
developer.language = "Python"

developer.introduce()


# Example 8: Multiple methods
print("\n=== Example 8: Multiple Methods ===")


class Dog:
    def bark(self):
        print(f"{self.name} says Woof!")

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


dog = Dog()

dog.name = "Buddy"

dog.bark()
dog.eat()
dog.sleep()


# Example 9: Methods with parameters
print("\n=== Example 9: Method Parameters ===")


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return None

        return a / b


calculator = Calculator()

print(f"Addition: {calculator.add(20, 5)}")
print(f"Subtraction: {calculator.subtract(20, 5)}")
print(f"Multiplication: {calculator.multiply(20, 5)}")
print(f"Division: {calculator.divide(20, 5)}")


# Example 10: Constructor introduction
print("\n=== Example 10: Object Initialization ===")


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: {self.price:,} yen")


book1 = Book("Python Basics", "Alex", 2500)
book2 = Book("Web Development", "James", 3200)

book1.display_info()
book2.display_info()


# Example 11: Student card
print("\n=== Example 11: Student Card ===")


class StudentCard:
    def __init__(self, student_id, name, major):
        self.student_id = student_id
        self.name = name
        self.major = major

    def display_card(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Major: {self.major}")


card = StudentCard(
    "S001",
    "Wai Yan",
    "Information Technology"
)

card.display_card()


# Example 12: Rectangle class
print("\n=== Example 12: Rectangle ===")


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


# Example 13: Student grade management
print("\n=== Example 13: Student Grade Management ===")


class StudentRecord:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores.copy()

    def calculate_average(self):
        if not self.scores:
            return None

        return sum(self.scores) / len(self.scores)

    def display_result(self):
        average = self.calculate_average()

        print(f"\nStudent: {self.name}")

        if average is None:
            print("No scores available.")
            return

        status = "Pass" if average >= 60 else "Fail"

        print(f"Average: {average:.2f}")
        print(f"Status: {status}")


students = [
    StudentRecord("Wai", [85, 90, 78]),
    StudentRecord("Alice", [92, 88, 95]),
    StudentRecord("John", [50, 55, 60])
]

for student in students:
    student.display_result()


# Example 14: Bank account
print("\n=== Example 14: Bank Account ===")


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
            return

        self.balance += amount
        print(f"Deposited: {amount:,} yen")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        if amount > self.balance:
            print("Insufficient balance.")
            return

        self.balance -= amount
        print(f"Withdrawn: {amount:,} yen")

    def display_balance(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance:,} yen")


account = BankAccount("Wai Yan", 50000)

account.deposit(20000)
account.withdraw(15000)
account.display_balance()


# Example 15: TOEIC progress tracker
print("\n=== Example 15: TOEIC Progress Tracker ===")


class ToeicTracker:
    def __init__(self, listening, reading, target=900):
        self.listening = listening
        self.reading = reading
        self.target = target

    def total_score(self):
        return self.listening + self.reading

    def remaining_points(self):
        return max(0, self.target - self.total_score())

    def display_progress(self):
        print(f"Listening: {self.listening}")
        print(f"Reading: {self.reading}")
        print(f"Total score: {self.total_score()}")
        print(f"Target score: {self.target}")
        print(f"Remaining points: {self.remaining_points()}")


toeic = ToeicTracker(430, 340)

toeic.display_progress()


# Example 16: Study tracker
print("\n=== Example 16: Study Tracker ===")


class StudyTracker:
    def __init__(self, subject, goal):
        self.subject = subject
        self.goal = goal
        self.total_minutes = 0

    def add_study_time(self, minutes):
        if minutes <= 0:
            print("Invalid study time.")
            return

        self.total_minutes += minutes

    def display_progress(self):
        remaining = max(0, self.goal - self.total_minutes)

        print(f"Subject: {self.subject}")
        print(f"Total minutes: {self.total_minutes}")
        print(f"Remaining minutes: {remaining}")

        if self.total_minutes >= self.goal:
            print("Goal achieved!")


python_tracker = StudyTracker("Python", 300)
english_tracker = StudyTracker("TOEIC", 420)

python_tracker.add_study_time(120)
python_tracker.add_study_time(90)

english_tracker.add_study_time(60)
english_tracker.add_study_time(120)

python_tracker.display_progress()
english_tracker.display_progress()


# Example 17: Object identity
print("\n=== Example 17: Object Identity ===")


class Sample:
    pass


object_a = Sample()
object_b = Sample()
object_c = object_a

print(f"A is B: {object_a is object_b}")
print(f"A is C: {object_a is object_c}")


# Example 18: Check object types
print("\n=== Example 18: Object Types ===")

print(isinstance(account, BankAccount))
print(isinstance(toeic, ToeicTracker))
print(isinstance(account, StudentRecord))
print(isinstance(python_tracker, StudyTracker))


# Example 19: RPG character
print("\n=== Example 19: RPG Character ===")


class RpgCharacter:
    def __init__(self, name, hp, attack_power, defense):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense

    def display_status(self):
        print(f"\nName: {self.name}")
        print(f"HP: {self.hp}/{self.max_hp}")
        print(f"Attack: {self.attack_power}")
        print(f"Defense: {self.defense}")

    def attack(self, target):
        if not self.is_alive() or not target.is_alive():
            return

        damage = max(1, self.attack_power - target.defense)
        target.hp = max(0, target.hp - damage)

        print(
            f"{self.name} attacks {target.name} "
            f"for {damage} damage!"
        )

    def heal(self, amount):
        if amount <= 0 or not self.is_alive():
            return

        previous_hp = self.hp
        self.hp = min(self.max_hp, self.hp + amount)

        recovered = self.hp - previous_hp

        print(f"{self.name} recovered {recovered} HP.")

    def is_alive(self):
        return self.hp > 0


knight = RpgCharacter("Knight", 100, 25, 10)
wizard = RpgCharacter("Wizard", 80, 30, 5)

knight.display_status()
wizard.display_status()

knight.attack(wizard)
wizard.attack(knight)

knight.heal(10)

knight.display_status()
wizard.display_status()


# Example 20: Interactive RPG battle simulator
print("\n=== Example 20: RPG Battle Simulator ===")


def main():
    """Run a simple turn-based battle simulator."""
    player = RpgCharacter("Knight", 100, 30, 10)
    enemy = RpgCharacter("Shadow Beast", 120, 25, 8)

    potions = 3

    print("\n=== Battle Start ===")

    while player.is_alive() and enemy.is_alive():
        print(f"\nPlayer HP: {player.hp}/{player.max_hp}")
        print(f"Enemy HP: {enemy.hp}/{enemy.max_hp}")
        print(f"Potions: {potions}")

        print("\n--- Battle Menu ---")
        print("1. Attack")
        print("2. Heal")
        print("3. Show status")
        print("4. Run away")

        choice = input("Select an action: ").strip()

        match choice:
            case "1":
                player.attack(enemy)

            case "2":
                if potions <= 0:
                    print("No potions remaining.")
                    continue

                if player.hp == player.max_hp:
                    print("HP is already full.")
                    continue

                player.heal(30)
                potions -= 1

            case "3":
                player.display_status()
                enemy.display_status()
                continue

            case "4":
                print("You escaped from the battle.")
                return

            case _:
                print("Invalid action.")
                continue

        if enemy.is_alive():
            enemy.attack(player)

    if player.is_alive():
        print("\nVictory! You defeated the enemy.")
    else:
        print("\nGame over! You were defeated.")


if __name__ == "__main__":
    main()