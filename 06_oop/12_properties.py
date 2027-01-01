# Topic: Properties
# Objective: Understand @property, setters, deleters,
# read-only attributes, and data validation.


# Example 1: Basic property
print("=== Example 1: Basic Property ===")


class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name


person = Person("Wai Yan")

print(f"Name: {person.name}")


# Example 2: Property setter
print("\n=== Example 2: Property Setter ===")


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        if type(value) is not int:
            raise TypeError("Score must be an integer.")

        if not 0 <= value <= 100:
            raise ValueError("Score must be between 0 and 100.")

        self._score = value


student = Student("Wai Yan", 85)

print(f"Original Score: {student.score}")

student.score = 95

print(f"Updated Score: {student.score}")

try:
    student.score = 150
except ValueError as error:
    print(f"Error: {error}")

print(f"Current Score: {student.score}")


# Example 3: Property deleter
print("\n=== Example 3: Property Deleter ===")


class User:
    def __init__(self, username):
        self.username = username

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, value):
        if not value.strip():
            raise ValueError("Username cannot be empty.")

        self._username = value.strip()

    @username.deleter
    def username(self):
        print("Username has been deleted.")
        del self._username


user = User("WaiYan")

print(f"Username: {user.username}")

user.username = "PythonDeveloper"

print(f"Updated Username: {user.username}")

del user.username

try:
    print(user.username)
except AttributeError:
    print("Username no longer exists.")


# Example 4: Read-only property
print("\n=== Example 4: Read-Only Property ===")


class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    @property
    def annual_salary(self):
        return self.monthly_salary * 12


employee = Employee("Wai Yan", 350000)

print(f"Monthly Salary: {employee.monthly_salary:,} yen")
print(f"Annual Salary: {employee.annual_salary:,} yen")

employee.monthly_salary = 400000

print(f"Updated Annual Salary: {employee.annual_salary:,} yen")

try:
    employee.annual_salary = 10000000
except AttributeError:
    print("Annual salary is read-only.")


# Example 5: Temperature conversion
print("\n=== Example 5: Temperature Conversion ===")


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature is below absolute zero.")

        self._celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9

    @property
    def kelvin(self):
        return self.celsius + 273.15


temperature = Temperature(30)

print(f"Celsius: {temperature.celsius:.2f}")
print(f"Fahrenheit: {temperature.fahrenheit:.2f}")
print(f"Kelvin: {temperature.kelvin:.2f}")

temperature.fahrenheit = 68

print("\n--- Updated Temperature ---")
print(f"Celsius: {temperature.celsius:.2f}")
print(f"Fahrenheit: {temperature.fahrenheit:.2f}")
print(f"Kelvin: {temperature.kelvin:.2f}")


# Example 6: TOEIC score management
print("\n=== Example 6: TOEIC Score Management ===")


class ToeicStudent:
    def __init__(self, name, listening, reading):
        self.name = name
        self.listening = listening
        self.reading = reading
        self.target = 900

    @staticmethod
    def validate_score(value):
        if type(value) is not int:
            raise TypeError("Score must be an integer.")

        if not 5 <= value <= 495 or value % 5 != 0:
            raise ValueError("Invalid TOEIC section score.")

    @property
    def listening(self):
        return self._listening

    @listening.setter
    def listening(self, value):
        self.validate_score(value)
        self._listening = value

    @property
    def reading(self):
        return self._reading

    @reading.setter
    def reading(self, value):
        self.validate_score(value)
        self._reading = value

    @property
    def total_score(self):
        return self.listening + self.reading

    @property
    def remaining_points(self):
        return max(0, self.target - self.total_score)

    @property
    def achieved(self):
        return self.total_score >= self.target

    def show_result(self):
        print(f"Name: {self.name}")
        print(f"Listening: {self.listening}")
        print(f"Reading: {self.reading}")
        print(f"Total Score: {self.total_score}")
        print(f"Target Score: {self.target}")
        print(f"Remaining Points: {self.remaining_points}")
        print(f"Target Achieved: {self.achieved}")


learner = ToeicStudent("Wai Yan", 430, 340)

learner.show_result()

print("\n--- Updated TOEIC Score ---")

learner.listening = 470
learner.reading = 440

learner.show_result()


# Example 7: RPG health management
print("\n=== Example 7: RPG Health Management ===")


class RpgCharacter:
    def __init__(self, name, max_hp):
        if max_hp <= 0:
            raise ValueError("Maximum HP must be positive.")

        self.name = name
        self._max_hp = max_hp
        self.hp = max_hp

    @property
    def max_hp(self):
        return self._max_hp

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(value, self.max_hp))

    @property
    def is_alive(self):
        return self.hp > 0

    @property
    def health_percentage(self):
        return self.hp / self.max_hp * 100

    def take_damage(self, damage):
        if damage <= 0:
            print("Invalid damage.")
            return

        self.hp -= damage

    def heal(self, amount):
        if amount <= 0:
            print("Invalid healing amount.")
            return

        self.hp += amount

    def show_status(self):
        print(f"Character: {self.name}")
        print(f"HP: {self.hp}/{self.max_hp}")
        print(f"Health: {self.health_percentage:.1f}%")
        print(f"Alive: {self.is_alive}")


hero = RpgCharacter("Knight", 100)

hero.show_status()

print("\n--- Taking Damage ---")
hero.take_damage(60)
hero.show_status()

print("\n--- Healing ---")
hero.heal(200)
hero.show_status()

print("\n--- Critical Damage ---")
hero.take_damage(500)
hero.show_status()


# Example 8: Interactive product management system
print("\n=== Example 8: Product Management System ===")


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Product name cannot be empty.")

        self._name = value.strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if type(value) is not int or value <= 0:
            raise ValueError("Price must be a positive integer.")

        self._price = value

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if type(value) is not int or value < 0:
            raise ValueError("Stock must be a non-negative integer.")

        self._stock = value

    @property
    def total_value(self):
        return self.price * self.stock

    @property
    def is_available(self):
        return self.stock > 0

    def purchase(self, quantity):
        if quantity <= 0:
            print("Invalid quantity.")
            return

        if quantity > self.stock:
            print("Insufficient stock.")
            return

        self.stock -= quantity

        print("Purchase successful!")
        print(f"Total Payment: {self.price * quantity:,} yen")

    def show_information(self):
        print("\n--- Product Information ---")
        print(f"Name: {self.name}")
        print(f"Price: {self.price:,} yen")
        print(f"Stock: {self.stock}")
        print(f"Total Value: {self.total_value:,} yen")
        print(f"Available: {self.is_available}")


product = Product("Laptop", 150000, 10)

while True:
    print("\n===== PRODUCT MANAGEMENT =====")
    print("1. Show Product Information")
    print("2. Update Product Name")
    print("3. Update Price")
    print("4. Update Stock")
    print("5. Purchase Product")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    try:
        if choice == "1":
            product.show_information()

        elif choice == "2":
            product.name = input("Enter new product name: ")
            print("Product name updated.")

        elif choice == "3":
            product.price = int(input("Enter new price: "))
            print("Price updated.")

        elif choice == "4":
            product.stock = int(input("Enter new stock: "))
            print("Stock updated.")

        elif choice == "5":
            quantity = int(input("Enter quantity: "))
            product.purchase(quantity)

        elif choice == "6":
            print("Program finished.")
            break

        else:
            print("Invalid option.")

    except ValueError as error:
        print(f"Error: {error}")