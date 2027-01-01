# Topic: Object Initialization and Self
# Objective: Understand the __init__ method, instance attributes,
# default values, input validation, and independent object states.


# Example 1: Basic initialization
print("=== Example 1: Basic Initialization ===")


class Person:
    def __init__(self):
        print("A new person object has been created.")


person = Person()


# Example 2: Initialization with parameters
print("\n=== Example 2: Initialization with Parameters ===")


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student = Student("Wai Yan", 24)

print(f"Name: {student.name}")
print(f"Age: {student.age}")


# Example 3: Multiple instances
print("\n=== Example 3: Multiple Instances ===")

student1 = Student("Wai", 24)
student2 = Student("Alice", 22)
student3 = Student("John", 21)

print(f"{student1.name}: {student1.age}")
print(f"{student2.name}: {student2.age}")
print(f"{student3.name}: {student3.age}")


# Example 4: Independent instance attributes
print("\n=== Example 4: Independent Attributes ===")

student1.age = 25

print(f"Student 1 age: {student1.age}")
print(f"Student 2 age: {student2.age}")
print(f"Student 3 age: {student3.age}")


# Example 5: Multiple attributes
print("\n=== Example 5: Multiple Attributes ===")


class Developer:
    def __init__(self, name, language, experience):
        self.name = name
        self.language = language
        self.experience = experience

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Language: {self.language}")
        print(f"Experience: {self.experience} years")


developer = Developer("Wai Yan", "Python", 1)

developer.display_info()


# Example 6: Default parameter values
print("\n=== Example 6: Default Parameters ===")


class User:
    def __init__(self, username, role="User", active=True):
        self.username = username
        self.role = role
        self.active = active

    def display_info(self):
        print(f"Username: {self.username}")
        print(f"Role: {self.role}")
        print(f"Active: {self.active}")


user1 = User("Wai")
user2 = User("Alice", "Admin")
user3 = User("John", active=False)

user1.display_info()
user2.display_info()
user3.display_info()


# Example 7: Keyword arguments
print("\n=== Example 7: Keyword Arguments ===")


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display_product(self):
        print(f"Product: {self.name}")
        print(f"Price: {self.price:,} yen")
        print(f"Stock: {self.stock}")


product = Product(
    stock=10,
    name="Laptop",
    price=120000
)

product.display_product()


# Example 8: Calculated attributes
print("\n=== Example 8: Calculated Attributes ===")


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.initial_area = width * height

    def calculate_area(self):
        return self.width * self.height


rectangle = Rectangle(10, 5)

print(f"Width: {rectangle.width}")
print(f"Height: {rectangle.height}")
print(f"Initial area: {rectangle.initial_area}")

rectangle.width = 20

print(f"Updated area: {rectangle.calculate_area()}")


# Example 9: Input validation during initialization
print("\n=== Example 9: Input Validation ===")


class ExamScore:
    def __init__(self, name, score):
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100.")

        self.name = name
        self.score = score

    def display_result(self):
        print(f"{self.name}: {self.score} points")


try:
    valid_student = ExamScore("Wai", 85)
    valid_student.display_result()

    invalid_student = ExamScore("John", 120)

except ValueError as error:
    print(f"Error: {error}")


# Example 10: Initialize a list attribute
print("\n=== Example 10: List Attributes ===")


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, name):
        self.students.append(name)

    def display_students(self):
        print(f"\nCourse: {self.course_name}")

        for index, name in enumerate(self.students, start=1):
            print(f"{index}. {name}")


python_course = Course("Python Programming")
english_course = Course("English")

python_course.add_student("Wai")
python_course.add_student("Alice")

english_course.add_student("John")

python_course.display_students()
english_course.display_students()


# Example 11: Initialize a dictionary attribute
print("\n=== Example 11: Dictionary Attributes ===")


class StudentRecord:
    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, subject, score):
        if not 0 <= score <= 100:
            raise ValueError("Invalid score.")

        self.scores[subject] = score

    def calculate_average(self):
        if not self.scores:
            return None

        return sum(self.scores.values()) / len(self.scores)

    def display_report(self):
        print(f"Student: {self.name}")

        for subject, score in self.scores.items():
            print(f"{subject}: {score}")

        average = self.calculate_average()

        if average is not None:
            print(f"Average: {average:.2f}")


student = StudentRecord("Wai Yan")

student.add_score("Python", 95)
student.add_score("English", 85)
student.add_score("Mathematics", 90)

student.display_report()


# Example 12: Avoid shared mutable default arguments
print("\n=== Example 12: Safe List Initialization ===")


class ShoppingCart:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def add_item(self, item):
        self.items.append(item)


cart1 = ShoppingCart()
cart2 = ShoppingCart()

cart1.add_item("Laptop")
cart1.add_item("Mouse")

cart2.add_item("Keyboard")

print(f"Cart 1: {cart1.items}")
print(f"Cart 2: {cart2.items}")


# Example 13: Calling methods inside __init__
print("\n=== Example 13: Methods Inside Initialization ===")


class Account:
    def __init__(self, username):
        self.username = username
        self.display_welcome()

    def display_welcome(self):
        print(f"Welcome, {self.username}!")


account = Account("Nelwaiyanlin")


# Example 14: Attribute inspection
print("\n=== Example 14: Attribute Inspection ===")


class Laptop:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage


laptop = Laptop("Lenovo", 16, 512)

print(vars(laptop))

print(f"Has RAM: {hasattr(laptop, 'ram')}")
print(f"Has GPU: {hasattr(laptop, 'gpu')}")

print(f"Brand: {getattr(laptop, 'brand')}")

setattr(laptop, "ram", 32)

print(f"Updated RAM: {laptop.ram} GB")


# Example 15: Type hints in initialization
print("\n=== Example 15: Type Hints ===")


class Employee:
    def __init__(
        self,
        name: str,
        department: str,
        salary: int
    ) -> None:
        self.name = name
        self.department = department
        self.salary = salary

    def annual_salary(self) -> int:
        return self.salary * 12


employee = Employee("Wai", "Engineering", 300000)

print(f"Employee: {employee.name}")
print(f"Annual salary: {employee.annual_salary():,} yen")


# Example 16: TOEIC progress tracker
print("\n=== Example 16: TOEIC Progress Tracker ===")


class ToeicTracker:
    def __init__(self, target=900):
        self.target = target
        self.records = []

    def add_record(self, listening, reading):
        total = listening + reading

        self.records.append({
            "listening": listening,
            "reading": reading,
            "total": total
        })

    def display_progress(self):
        if not self.records:
            print("No records available.")
            return

        for index, record in enumerate(self.records, start=1):
            print(f"Test {index}: {record['total']} points")

        highest = max(record["total"] for record in self.records)

        print(f"Highest score: {highest}")
        print(f"Target score: {self.target}")
        print(f"Remaining points: {max(0, self.target - highest)}")


tracker = ToeicTracker()

# Sample test records
tracker.add_record(350, 280)
tracker.add_record(390, 310)
tracker.add_record(430, 340)

tracker.display_progress()


# Example 17: RPG character initialization
print("\n=== Example 17: RPG Character Initialization ===")


class RpgCharacter:
    def __init__(self, name, hp, attack_power, defense, level=1):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.level = level
        self.experience = 0
        self.inventory = []

    def add_item(self, item):
        self.inventory.append(item)

    def level_up(self):
        self.level += 1
        self.max_hp += 20
        self.hp = self.max_hp
        self.attack_power += 5
        self.defense += 3

        print(f"{self.name} reached level {self.level}!")

    def display_status(self):
        print(f"\nName: {self.name}")
        print(f"Level: {self.level}")
        print(f"HP: {self.hp}/{self.max_hp}")
        print(f"Attack: {self.attack_power}")
        print(f"Defense: {self.defense}")
        print(f"Inventory: {self.inventory}")


knight = RpgCharacter("Knight", 100, 25, 15)
wizard = RpgCharacter("Wizard", 80, 35, 5)
archer = RpgCharacter("Archer", 90, 30, 10)

knight.add_item("Iron Sword")
knight.add_item("Health Potion")

wizard.add_item("Magic Staff")
archer.add_item("Wooden Bow")

knight.level_up()

knight.display_status()
wizard.display_status()
archer.display_status()


# Example 18: Interactive student management system
print("\n=== Example 18: Student Management System ===")


class UniversityStudent:
    def __init__(self, student_id, name, major):
        self.student_id = student_id
        self.name = name
        self.major = major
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

    def display_profile(self):
        print("\n--- Student Profile ---")
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Major: {self.major}")

        if not self.scores:
            print("No scores registered.")
            return

        print("\n--- Academic Results ---")

        for subject, score in self.scores.items():
            print(f"{subject}: {score}")

        average = self.calculate_average()

        print(f"Average: {average:.2f}")

        status = "Pass" if average >= 60 else "Fail"

        print(f"Status: {status}")


def main():
    """Run the interactive student management system."""
    students = {}

    while True:
        print("\n--- Student Management Menu ---")
        print("1. Register student")
        print("2. Add or update score")
        print("3. View student profile")
        print("4. View all students")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Select an option: ").strip()

        match choice:
            case "1":
                student_id = input("Student ID: ").strip()

                if not student_id:
                    print("Student ID cannot be empty.")
                    continue

                if student_id in students:
                    print("Student already exists.")
                    continue

                name = input("Name: ").strip()
                major = input("Major: ").strip()

                if not name or not major:
                    print("Name and major are required.")
                    continue

                students[student_id] = UniversityStudent(
                    student_id, name, major
                )

                print("Student registered successfully.")

            case "2":
                student_id = input("Student ID: ").strip()

                if student_id not in students:
                    print("Student not found.")
                    continue

                subject = input("Subject: ").strip().title()

                if not subject:
                    print("Subject cannot be empty.")
                    continue

                try:
                    score = int(input("Score (0-100): "))
                except ValueError:
                    print("Please enter an integer.")
                    continue

                student = students[student_id]

                if student.add_score(subject, score):
                    print("Score saved successfully.")
                else:
                    print("Invalid score.")

            case "3":
                student_id = input("Student ID: ").strip()

                if student_id in students:
                    students[student_id].display_profile()
                else:
                    print("Student not found.")

            case "4":
                if not students:
                    print("No students registered.")
                    continue

                for student in students.values():
                    student.display_profile()

            case "5":
                student_id = input("Student ID: ").strip()

                if student_id in students:
                    del students[student_id]
                    print("Student deleted successfully.")
                else:
                    print("Student not found.")

            case "6":
                print("Student management system closed.")
                break

            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()