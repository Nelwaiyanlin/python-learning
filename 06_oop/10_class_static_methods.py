# Topic: Class Methods and Static Methods
# Objective: Understand instance methods, class methods,
# static methods, and alternative constructors.


# Example 1: Instance methods
print("=== Example 1: Instance Methods ===")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


person = Person("Wai Yan", 24)
person.introduce()


# Example 2: Class methods
print("\n=== Example 2: Class Methods ===")


class Student:
    school_name = "Nippon Institute of Technology"
    student_count = 0

    def __init__(self, name):
        self.name = name
        Student.student_count += 1

    def introduce(self):
        print(f"Name: {self.name}")
        print(f"University: {self.school_name}")

    @classmethod
    def change_school(cls, new_school):
        cls.school_name = new_school

    @classmethod
    def get_student_count(cls):
        return cls.student_count


student1 = Student("Wai Yan")
student2 = Student("Alex")
student3 = Student("Emily")

student1.introduce()
student2.introduce()

print(f"Total Students: {Student.get_student_count()}")

Student.change_school("International University")

print("\n--- Updated University ---")
student1.introduce()
student2.introduce()


# Example 3: Static methods
print("\n=== Example 3: Static Methods ===")


class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")

        return a / b


print(f"Addition: {Calculator.add(10, 5)}")
print(f"Subtraction: {Calculator.subtract(10, 5)}")
print(f"Multiplication: {Calculator.multiply(10, 5)}")
print(f"Division: {Calculator.divide(10, 5)}")


# Example 4: Alternative constructors
print("\n=== Example 4: Alternative Constructors ===")


class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    @classmethod
    def from_string(cls, data):
        name, age, salary = data.split(",")
        return cls(name.strip(), int(age), int(salary))

    def show_information(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Monthly Salary: {self.salary:,} yen")


employee1 = Employee("Wai Yan", 24, 350000)

employee2 = Employee.from_string(
    "Alex,28,450000"
)

employee1.show_information()
print()
employee2.show_information()


# Example 5: Temperature converter
print("\n=== Example 5: Temperature Converter ===")


class TemperatureConverter:

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def celsius_to_kelvin(celsius):
        return celsius + 273.15


print(TemperatureConverter.celsius_to_fahrenheit(30))
print(TemperatureConverter.fahrenheit_to_celsius(86))
print(TemperatureConverter.celsius_to_kelvin(30))


# Example 6: TOEIC score management
print("\n=== Example 6: TOEIC Score Management ===")


class ToeicStudent:
    target_score = 900

    def __init__(self, name, listening, reading):
        if not self.is_valid_score(listening):
            raise ValueError("Invalid listening score.")

        if not self.is_valid_score(reading):
            raise ValueError("Invalid reading score.")

        self.name = name
        self.listening = listening
        self.reading = reading

    def total_score(self):
        return self.listening + self.reading

    def show_result(self):
        total = self.total_score()

        print(f"Name: {self.name}")
        print(f"Listening: {self.listening}")
        print(f"Reading: {self.reading}")
        print(f"Total Score: {total}")
        print(f"Target Score: {self.target_score}")

        if total >= self.target_score:
            print("Target achieved!")
        else:
            remaining = self.target_score - total
            print(f"Remaining Points: {remaining}")

    @classmethod
    def change_target(cls, new_target):
        if 10 <= new_target <= 990 and new_target % 5 == 0:
            cls.target_score = new_target
        else:
            raise ValueError("Invalid target score.")

    @staticmethod
    def is_valid_score(score):
        return 5 <= score <= 495 and score % 5 == 0


learner = ToeicStudent("Wai Yan", 430, 340)

learner.show_result()

print("\n--- Updated Target ---")

ToeicStudent.change_target(950)
learner.show_result()

print("\n--- Score Validation ---")
print(ToeicStudent.is_valid_score(450))
print(ToeicStudent.is_valid_score(600))


# Example 7: Product management system
print("\n=== Example 7: Product Management ===")


class Product:
    product_count = 0
    discount_rate = 0.10

    def __init__(self, name, price):
        if not self.is_valid_price(price):
            raise ValueError("Invalid product price.")

        self.name = name
        self.price = price

        Product.product_count += 1

    def calculate_discount(self):
        return int(self.price * self.discount_rate)

    def final_price(self):
        return self.price - self.calculate_discount()

    def show_product(self):
        print(f"Product: {self.name}")
        print(f"Original Price: {self.price:,} yen")
        print(f"Discount: {self.calculate_discount():,} yen")
        print(f"Final Price: {self.final_price():,} yen")

    @classmethod
    def change_discount(cls, rate):
        if 0 <= rate <= 1:
            cls.discount_rate = rate
        else:
            raise ValueError("Invalid discount rate.")

    @classmethod
    def get_product_count(cls):
        return cls.product_count

    @classmethod
    def from_string(cls, data):
        name, price = data.split(",")
        return cls(name.strip(), int(price))

    @staticmethod
    def is_valid_price(price):
        return type(price) is int and price > 0


products = [
    Product("Laptop", 150000),
    Product("Keyboard", 12000),
    Product.from_string("Mouse,5000")
]

for product in products:
    product.show_product()
    print()

print(f"Total Products: {Product.get_product_count()}")

Product.change_discount(0.20)

print("\n--- New Discount Rate: 20% ---")

for product in products:
    product.show_product()
    print()


# Example 8: Interactive student management system
print("=== Example 8: Student Management System ===")


class UniversityStudent:
    university = "Nippon Institute of Technology"
    student_count = 0

    def __init__(self, name, score):
        if not self.validate_score(score):
            raise ValueError("Invalid score.")

        self.name = name
        self.score = score

        UniversityStudent.student_count += 1
        self.student_id = UniversityStudent.student_count

    def get_grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        else:
            return "F"

    def show_information(self):
        print(f"Student ID: {self.student_id:03d}")
        print(f"Name: {self.name}")
        print(f"University: {self.university}")
        print(f"Score: {self.score}")
        print(f"Grade: {self.get_grade()}")

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name

    @classmethod
    def get_total_students(cls):
        return cls.student_count

    @staticmethod
    def validate_score(score):
        return type(score) is int and 0 <= score <= 100


students = []

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Register Student")
    print("2. Show All Students")
    print("3. Show Student Count")
    print("4. Change University")
    print("5. Calculate Average Score")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        name = input("Enter student name: ").strip()

        if not name:
            print("Student name cannot be empty.")
            continue

        try:
            score = int(input("Enter score (0-100): "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if not UniversityStudent.validate_score(score):
            print("Score must be between 0 and 100.")
            continue

        new_student = UniversityStudent(name, score)
        students.append(new_student)

        print("Student registered successfully!")

    elif choice == "2":
        if not students:
            print("No students registered.")
            continue

        print("\n--- Student List ---")

        for student in students:
            student.show_information()
            print()

    elif choice == "3":
        count = UniversityStudent.get_total_students()
        print(f"Total Students: {count}")

    elif choice == "4":
        new_name = input("Enter new university name: ").strip()

        if not new_name:
            print("University name cannot be empty.")
            continue

        UniversityStudent.change_university(new_name)
        print("University updated successfully.")

    elif choice == "5":
        if not students:
            print("No students registered.")
            continue

        total = sum(student.score for student in students)
        average = total / len(students)

        print(f"Average Score: {average:.2f}")

    elif choice == "6":
        print("Program finished.")
        break

    else:
        print("Invalid option. Please try again.")