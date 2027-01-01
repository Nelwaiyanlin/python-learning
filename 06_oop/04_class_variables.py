# Topic: Class Variables and Instance Variables
# Objective: Understand shared class attributes, independent
# instance attributes, attribute shadowing, and state management.


# Example 1: Basic class variable
print("=== Example 1: Class Variable ===")


class Student:
    university = "Nippon Institute of Technology"

    def __init__(self, name):
        self.name = name


student1 = Student("Wai")
student2 = Student("Alice")

print(student1.university)
print(student2.university)
print(Student.university)


# Example 2: Instance variables
print("\n=== Example 2: Instance Variables ===")


class Person:
    country = "Japan"

    def __init__(self, name, age):
        self.name = name
        self.age = age


person1 = Person("Wai", 24)
person2 = Person("Alice", 22)

print(f"{person1.name}: {person1.age}, {person1.country}")
print(f"{person2.name}: {person2.age}, {person2.country}")


# Example 3: Modify a class variable
print("\n=== Example 3: Modify Class Variable ===")

Student.university = "Example University"

print(student1.university)
print(student2.university)


# Example 4: Modify an instance variable
print("\n=== Example 4: Modify Instance Variable ===")

student1.name = "Wai Yan"

print(f"Student 1: {student1.name}")
print(f"Student 2: {student2.name}")


# Example 5: Attribute shadowing
print("\n=== Example 5: Attribute Shadowing ===")


class Car:
    wheels = 4

    def __init__(self, model):
        self.model = model


car1 = Car("Car A")
car2 = Car("Car B")

car1.wheels = 6

print(f"Car 1 wheels: {car1.wheels}")
print(f"Car 2 wheels: {car2.wheels}")
print(f"Class wheels: {Car.wheels}")


# Example 6: Remove an instance override
print("\n=== Example 6: Remove Attribute Override ===")

del car1.wheels

print(f"Car 1 wheels: {car1.wheels}")
print(f"Car 2 wheels: {car2.wheels}")


# Example 7: Count created objects
print("\n=== Example 7: Object Counter ===")


class Employee:
    total_created = 0

    def __init__(self, name):
        self.name = name
        Employee.total_created += 1


employee1 = Employee("Wai")
employee2 = Employee("Alice")
employee3 = Employee("John")

print(f"Total employees created: {Employee.total_created}")


# Example 8: Automatic student ID generation
print("\n=== Example 8: Automatic ID Generation ===")


class UniversityStudent:
    next_id = 1
    university = "Nippon Institute of Technology"

    def __init__(self, name):
        self.name = name
        self.student_id = f"S{UniversityStudent.next_id:03d}"

        UniversityStudent.next_id += 1

    def display_info(self):
        print(
            f"ID: {self.student_id} | "
            f"Name: {self.name} | "
            f"University: {self.university}"
        )


students = [
    UniversityStudent("Wai"),
    UniversityStudent("Alice"),
    UniversityStudent("John")
]

for student in students:
    student.display_info()


# Example 9: Shared discount rate
print("\n=== Example 9: Shared Discount Rate ===")


class Product:
    discount_percent = 10

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def calculate_discount(self):
        return self.price * self.discount_percent // 100

    def final_price(self):
        return self.price - self.calculate_discount()

    def display_price(self):
        print(f"{self.name}: {self.final_price():,} yen")


laptop = Product("Laptop", 120000)
mouse = Product("Mouse", 3000)

print("--- 10% Discount ---")

laptop.display_price()
mouse.display_price()

Product.discount_percent = 20

print("--- 20% Discount ---")

laptop.display_price()
mouse.display_price()


# Example 10: Shared mutable class variable problem
print("\n=== Example 10: Shared Mutable Variable ===")


class IncorrectCart:
    # Intentionally shared by all instances.
    items = []

    def add_item(self, item):
        self.items.append(item)


cart1 = IncorrectCart()
cart2 = IncorrectCart()

cart1.add_item("Laptop")
cart2.add_item("Mouse")

print(f"Cart 1: {cart1.items}")
print(f"Cart 2: {cart2.items}")


# Example 11: Independent mutable instance variables
print("\n=== Example 11: Independent Lists ===")


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)


cart1 = ShoppingCart()
cart2 = ShoppingCart()

cart1.add_item("Laptop")
cart2.add_item("Mouse")

print(f"Cart 1: {cart1.items}")
print(f"Cart 2: {cart2.items}")


# Example 12: Class constants
print("\n=== Example 12: Class Constants ===")


class Exam:
    PASSING_SCORE = 60
    MAX_SCORE = 100
    MIN_SCORE = 0

    def __init__(self, name, score):
        if not self.MIN_SCORE <= score <= self.MAX_SCORE:
            raise ValueError("Invalid score.")

        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= self.PASSING_SCORE

    def display_result(self):
        status = "Pass" if self.is_passed() else "Fail"

        print(f"{self.name}: {self.score} - {status}")


exam1 = Exam("Wai", 85)
exam2 = Exam("Alice", 95)
exam3 = Exam("John", 55)

exam1.display_result()
exam2.display_result()
exam3.display_result()


# Example 13: Shared TOEIC target
print("\n=== Example 13: TOEIC Target ===")


class ToeicStudent:
    target_score = 900

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def remaining_points(self):
        return max(0, self.target_score - self.score)

    def display_progress(self):
        print(
            f"{self.name} | "
            f"Score: {self.score} | "
            f"Target: {self.target_score} | "
            f"Remaining: {self.remaining_points()}"
        )


learner1 = ToeicStudent("Wai", 770)
learner2 = ToeicStudent("Alice", 850)
learner3 = ToeicStudent("John", 920)

learner1.display_progress()
learner2.display_progress()
learner3.display_progress()


# Example 14: Shared study statistics
print("\n=== Example 14: Shared Study Statistics ===")


class StudyTracker:
    total_students = 0
    total_study_minutes = 0

    def __init__(self, name):
        self.name = name
        self.study_minutes = 0

        StudyTracker.total_students += 1

    def study(self, minutes):
        if minutes <= 0:
            return False

        self.study_minutes += minutes
        StudyTracker.total_study_minutes += minutes

        return True

    def display_progress(self):
        print(f"{self.name}: {self.study_minutes} minutes")


tracker1 = StudyTracker("Wai")
tracker2 = StudyTracker("Alice")
tracker3 = StudyTracker("John")

tracker1.study(120)
tracker2.study(90)
tracker3.study(60)

tracker1.display_progress()
tracker2.display_progress()
tracker3.display_progress()

print(f"Total students: {StudyTracker.total_students}")
print(f"Total minutes: {StudyTracker.total_study_minutes}")


# Example 15: RPG character management
print("\n=== Example 15: RPG Character Management ===")


class RpgCharacter:
    total_characters = 0
    max_level = 100
    experience_required = 100

    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.level = 1
        self.experience = 0

        RpgCharacter.total_characters += 1

    def gain_experience(self, amount):
        if amount <= 0:
            return

        self.experience += amount

        while (
            self.experience >= self.experience_required
            and self.level < self.max_level
        ):
            self.level_up()

    def level_up(self):
        if self.level >= self.max_level:
            return

        if self.experience < self.experience_required:
            return

        self.experience -= self.experience_required
        self.level += 1
        self.hp += 20
        self.attack += 5

        print(f"{self.name} reached level {self.level}!")

    def display_status(self):
        print(f"\nName: {self.name}")
        print(f"Level: {self.level}")
        print(f"HP: {self.hp}")
        print(f"Attack: {self.attack}")
        print(f"Experience: {self.experience}")


knight = RpgCharacter("Knight", 100, 25)
wizard = RpgCharacter("Wizard", 80, 35)
archer = RpgCharacter("Archer", 90, 30)

knight.gain_experience(250)
wizard.gain_experience(150)
archer.gain_experience(50)

knight.display_status()
wizard.display_status()
archer.display_status()

print(f"\nTotal characters: {RpgCharacter.total_characters}")


# Example 16: Interactive employee management system
print("\n=== Example 16: Employee Management System ===")


class CompanyEmployee:
    company_name = "Example Tech"
    next_id = 1
    bonus_percent = 10

    def __init__(self, name, department, salary):
        if salary <= 0:
            raise ValueError("Salary must be positive.")

        self.employee_id = f"E{CompanyEmployee.next_id:03d}"
        self.name = name
        self.department = department
        self.salary = salary

        CompanyEmployee.next_id += 1

    def calculate_bonus(self):
        return self.salary * self.bonus_percent // 100

    def annual_income(self):
        return self.salary * 12 + self.calculate_bonus()

    def display_info(self):
        print("\n--- Employee Information ---")
        print(f"Company: {self.company_name}")
        print(f"ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Monthly salary: {self.salary:,} yen")
        print(f"Annual bonus: {self.calculate_bonus():,} yen")
        print(f"Annual income: {self.annual_income():,} yen")


def main():
    """Run the employee management system."""
    employees = {}

    while True:
        print("\n--- Employee Management Menu ---")
        print("1. Register employee")
        print("2. View all employees")
        print("3. Search employee")
        print("4. Change company name")
        print("5. Update bonus percentage")
        print("6. Show company statistics")
        print("7. Delete employee")
        print("8. Exit")

        choice = input("Select an option: ").strip()

        match choice:
            case "1":
                name = input("Employee name: ").strip()
                department = input("Department: ").strip()

                if not name or not department:
                    print("Name and department are required.")
                    continue

                try:
                    salary = int(input("Monthly salary: "))

                    employee = CompanyEmployee(
                        name, department, salary
                    )

                except ValueError:
                    print("Please enter a positive integer.")
                    continue

                employees[employee.employee_id] = employee

                print("Employee registered successfully.")
                print(f"Employee ID: {employee.employee_id}")

            case "2":
                if not employees:
                    print("No employees registered.")
                    continue

                for employee in employees.values():
                    employee.display_info()

            case "3":
                employee_id = input("Employee ID: ").strip().upper()

                if employee_id in employees:
                    employees[employee_id].display_info()
                else:
                    print("Employee not found.")

            case "4":
                new_name = input("New company name: ").strip()

                if not new_name:
                    print("Company name cannot be empty.")
                    continue

                CompanyEmployee.company_name = new_name

                print("Company name updated successfully.")

            case "5":
                try:
                    bonus = int(input("New bonus percentage: "))
                except ValueError:
                    print("Please enter an integer.")
                    continue

                if not 0 <= bonus <= 100:
                    print("Enter a percentage between 0 and 100.")
                    continue

                CompanyEmployee.bonus_percent = bonus

                print("Bonus percentage updated successfully.")

            case "6":
                if not employees:
                    print("No employees registered.")
                    continue

                total_salary = sum(
                    employee.salary
                    for employee in employees.values()
                )

                average_salary = total_salary / len(employees)

                total_annual_income = sum(
                    employee.annual_income()
                    for employee in employees.values()
                )

                print("\n--- Company Statistics ---")
                print(f"Company: {CompanyEmployee.company_name}")
                print(f"Employees: {len(employees)}")
                print(f"Total monthly salaries: {total_salary:,} yen")
                print(f"Average salary: {average_salary:,.0f} yen")
                print(f"Annual payroll: {total_annual_income:,} yen")

            case "7":
                employee_id = input("Employee ID: ").strip().upper()

                if employee_id in employees:
                    del employees[employee_id]
                    print("Employee deleted successfully.")
                else:
                    print("Employee not found.")

            case "8":
                print("Employee management system closed.")
                break

            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()