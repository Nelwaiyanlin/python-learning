# Topic: Abstract Classes and Abstraction
# Objective: Understand abstract base classes,
# abstract methods, and common interfaces.

from abc import ABC, abstractmethod
from math import pi


# Example 1: Basic abstract class
print("=== Example 1: Basic Abstract Class ===")


class Animal(ABC):

    @abstractmethod
    def speak(self):
        pass

    def sleep(self):
        print("The animal is sleeping.")


class Dog(Animal):

    def speak(self):
        print("Woof! Woof!")


class Cat(Animal):

    def speak(self):
        print("Meow! Meow!")


dog = Dog()
cat = Cat()

dog.speak()
dog.sleep()

cat.speak()
cat.sleep()


# Example 2: Abstract class restriction
print("\n=== Example 2: Abstract Class Restriction ===")

try:
    animal = Animal()
except TypeError as error:
    print(f"Error: {error}")


# Example 3: Shape calculation system
print("\n=== Example 3: Shape Calculation System ===")


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def show_information(self):
        print(f"Shape: {type(self).__name__}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius


shapes = [
    Rectangle(10, 5),
    Circle(5)
]

for shape in shapes:
    shape.show_information()
    print()


# Example 4: Employee management system
print("=== Example 4: Employee Management ===")


class Employee(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass

    def show_salary(self):
        print(f"Employee: {self.name}")
        print(f"Monthly Salary: {self.calculate_salary():,} yen")


class FullTimeEmployee(Employee):

    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):

    def __init__(self, name, hourly_rate, working_hours):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.working_hours = working_hours

    def calculate_salary(self):
        return self.hourly_rate * self.working_hours


employees = [
    FullTimeEmployee("Alex", 350000),
    PartTimeEmployee("Wai Yan", 1300, 80)
]

for employee in employees:
    employee.show_salary()
    print()


# Example 5: RPG character system
print("=== Example 5: RPG Character System ===")


class RpgCharacter(ABC):

    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    @abstractmethod
    def attack(self):
        pass

    @abstractmethod
    def special_skill(self):
        pass

    def show_status(self):
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Attack Power: {self.attack_power}")


class Warrior(RpgCharacter):

    def attack(self):
        print(f"{self.name} attacks with a sword!")
        return self.attack_power

    def special_skill(self):
        print(f"{self.name} uses Power Strike!")
        return self.attack_power * 2


class Mage(RpgCharacter):

    def attack(self):
        print(f"{self.name} casts a magic spell!")
        return self.attack_power

    def special_skill(self):
        print(f"{self.name} uses Fireball!")
        return self.attack_power * 3


class Dragon(RpgCharacter):

    def attack(self):
        print(f"{self.name} attacks with claws!")
        return self.attack_power

    def special_skill(self):
        print(f"{self.name} breathes fire!")
        return self.attack_power * 2.5


characters = [
    Warrior("Knight", 150, 30),
    Mage("Wizard", 100, 40),
    Dragon("Red Dragon", 300, 50)
]

for character in characters:
    character.show_status()

    normal_damage = character.attack()
    special_damage = character.special_skill()

    print(f"Normal Damage: {normal_damage}")
    print(f"Special Damage: {special_damage}")
    print()


# Example 6: Notification service
print("=== Example 6: Notification Service ===")


class NotificationService(ABC):

    @abstractmethod
    def send(self, message):
        pass


class EmailService(NotificationService):

    def send(self, message):
        print(f"[Email] {message}")


class SmsService(NotificationService):

    def send(self, message):
        print(f"[SMS] {message}")


class PushService(NotificationService):

    def send(self, message):
        print(f"[Push Notification] {message}")


services = [
    EmailService(),
    SmsService(),
    PushService()
]

for service in services:
    service.send("Your registration was successful.")


# Example 7: Interactive payment simulation
print("\n=== Example 7: Payment Simulation ===")


class PaymentMethod(ABC):

    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        self.__balance = balance

    @abstractmethod
    def pay(self, amount):
        pass

    def get_balance(self):
        return self.__balance

    def _deduct(self, amount):
        if amount <= 0:
            print("Invalid payment amount.")
            return False

        if amount > self.__balance:
            print("Insufficient funds.")
            return False

        self.__balance -= amount
        return True

    def show_balance(self):
        print(f"Remaining balance: {self.__balance:,} yen")


class CreditCard(PaymentMethod):

    def pay(self, amount):
        if self._deduct(amount):
            print("Credit card payment successful.")
            self.show_balance()
            return True

        return False


class PayPay(PaymentMethod):

    def pay(self, amount):
        if self._deduct(amount):
            print("PayPay payment successful.")
            self.show_balance()
            return True

        return False


class Cash(PaymentMethod):

    def pay(self, amount):
        if self._deduct(amount):
            print("Cash payment successful.")
            self.show_balance()
            return True

        return False


payment_methods = {
    "1": CreditCard(100000),
    "2": PayPay(30000),
    "3": Cash(20000)
}

transaction_history = []
total_spent = 0

while True:
    print("\n===== PAYMENT MENU =====")
    print("1. Credit Card")
    print("2. PayPay")
    print("3. Cash")
    print("4. Check Balances")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    if choice == "6":
        print("Thank you for using our system.")
        break

    elif choice == "4":
        print("\n--- Available Balances ---")

        for method in payment_methods.values():
            name = type(method).__name__
            print(f"{name}: {method.get_balance():,} yen")

        continue

    elif choice == "5":
        print("\n--- Transaction History ---")

        if not transaction_history:
            print("No transactions yet.")

        for index, record in enumerate(transaction_history, 1):
            print(f"{index}. {record}")

        continue

    elif choice not in payment_methods:
        print("Invalid option.")
        continue

    try:
        amount = int(input("Enter payment amount: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    selected_method = payment_methods[choice]

    if selected_method.pay(amount):
        method_name = type(selected_method).__name__

        transaction_history.append(
            f"{method_name} - {amount:,} yen"
        )

        total_spent += amount


print("\n===== PAYMENT SUMMARY =====")
print(f"Total Transactions: {len(transaction_history)}")
print(f"Total Spent: {total_spent:,} yen")