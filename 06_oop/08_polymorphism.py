# Topic: Polymorphism
# Objective: Understand how different objects respond
# to the same method call in different ways.


# Example 1: Basic polymorphism
print("=== Example 1: Basic Polymorphism ===")


class Dog:
    def speak(self):
        print("Woof! Woof!")


class Cat:
    def speak(self):
        print("Meow! Meow!")


class Bird:
    def speak(self):
        print("Chirp! Chirp!")


animals = [Dog(), Cat(), Bird()]

for animal in animals:
    animal.speak()


# Example 2: Polymorphism with inheritance
print("\n=== Example 2: Polymorphism with Inheritance ===")


class Vehicle:
    def move(self):
        print("The vehicle is moving.")


class Car(Vehicle):
    def move(self):
        print("The car is driving.")


class Airplane(Vehicle):
    def move(self):
        print("The airplane is flying.")


class Ship(Vehicle):
    def move(self):
        print("The ship is sailing.")


vehicles = [Car(), Airplane(), Ship()]

for vehicle in vehicles:
    vehicle.move()


# Example 3: Polymorphism with functions
print("\n=== Example 3: Polymorphism with Functions ===")


def make_animal_speak(animal):
    animal.speak()


make_animal_speak(Dog())
make_animal_speak(Cat())
make_animal_speak(Bird())


# Example 4: Built-in polymorphism
print("\n=== Example 4: Built-in Polymorphism ===")

print(len("Python"))
print(len([10, 20, 30, 40]))
print(len((1, 2, 3)))
print(len({"name": "Wai Yan", "age": 24}))

print(10 + 20)
print("Hello" + " World")
print([1, 2] + [3, 4])


# Example 5: Shape area calculation
print("\n=== Example 5: Shape Area Calculation ===")


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        from math import pi
        return pi * self.radius ** 2


shapes = [
    Rectangle(10, 5),
    Triangle(10, 5),
    Circle(5)
]

for shape in shapes:
    print(f"{type(shape).__name__}: {shape.area():.2f}")


# Example 6: RPG character system
print("\n=== Example 6: RPG Character System ===")


class RpgCharacter:
    def __init__(self, name, attack_power):
        self.name = name
        self.attack_power = attack_power

    def attack(self):
        raise NotImplementedError(
            "Each character must implement attack()."
        )


class Warrior(RpgCharacter):
    def attack(self):
        damage = self.attack_power + 10
        print(f"{self.name} attacks with a sword!")
        return damage


class Mage(RpgCharacter):
    def attack(self):
        damage = self.attack_power + 20
        print(f"{self.name} casts a fire spell!")
        return damage


class Archer(RpgCharacter):
    def attack(self):
        damage = self.attack_power + 5
        print(f"{self.name} shoots an arrow!")
        return damage


class Dragon(RpgCharacter):
    def attack(self):
        damage = self.attack_power + 30
        print(f"{self.name} breathes fire!")
        return damage


characters = [
    Warrior("Knight", 30),
    Mage("Wizard", 35),
    Archer("Hunter", 25),
    Dragon("Red Dragon", 50)
]

total_damage = 0

for character in characters:
    damage = character.attack()
    total_damage += damage
    print(f"Damage: {damage}\n")

print(f"Total Damage: {total_damage}")


# Example 7: Notification system
print("\n=== Example 7: Notification System ===")


class EmailNotification:
    def send(self, message):
        print(f"[Email] {message}")


class SmsNotification:
    def send(self, message):
        print(f"[SMS] {message}")


class PushNotification:
    def send(self, message):
        print(f"[Push Notification] {message}")


def send_notification(service, message):
    service.send(message)


services = [
    EmailNotification(),
    SmsNotification(),
    PushNotification()
]

for service in services:
    send_notification(service, "Your order has been shipped.")


# Example 8: Interactive payment simulation
print("\n=== Example 8: Payment Simulation ===")


class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError(
            "Each payment method must implement pay()."
        )


class CreditCard(PaymentMethod):
    def __init__(self, credit_limit):
        self.__available_credit = credit_limit

    def pay(self, amount):
        if amount <= 0:
            print("Invalid payment amount.")
            return False

        if amount > self.__available_credit:
            print("Credit limit exceeded.")
            return False

        self.__available_credit -= amount

        print("Credit card payment successful.")
        print(f"Amount: {amount:,} yen")
        print(f"Available credit: {self.__available_credit:,} yen")

        return True


class PayPay(PaymentMethod):
    def __init__(self, balance):
        self.__balance = balance

    def pay(self, amount):
        if amount <= 0:
            print("Invalid payment amount.")
            return False

        if amount > self.__balance:
            print("Insufficient PayPay balance.")
            return False

        self.__balance -= amount

        print("PayPay payment successful.")
        print(f"Amount: {amount:,} yen")
        print(f"Remaining balance: {self.__balance:,} yen")

        return True


class Cash(PaymentMethod):
    def __init__(self, wallet):
        self.__wallet = wallet

    def pay(self, amount):
        if amount <= 0:
            print("Invalid payment amount.")
            return False

        if amount > self.__wallet:
            print("Insufficient cash.")
            return False

        self.__wallet -= amount

        print("Cash payment successful.")
        print(f"Amount: {amount:,} yen")
        print(f"Remaining cash: {self.__wallet:,} yen")

        return True


def process_payment(payment_method, amount):
    print("\nProcessing payment...")
    return payment_method.pay(amount)


credit_card = CreditCard(100000)
paypay = PayPay(30000)
cash = Cash(20000)

payment_methods = {
    "1": credit_card,
    "2": paypay,
    "3": cash
}

total_spent = 0
successful_payments = 0

while True:
    print("\n===== PAYMENT SYSTEM =====")
    print("1. Credit Card")
    print("2. PayPay")
    print("3. Cash")
    print("4. Exit")

    choice = input("Select a payment method: ").strip()

    if choice == "4":
        print("\nThank you for using our payment system.")
        break

    if choice not in payment_methods:
        print("Invalid payment method.")
        continue

    try:
        amount = int(input("Enter payment amount: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    selected_method = payment_methods[choice]

    if process_payment(selected_method, amount):
        total_spent += amount
        successful_payments += 1

    print(f"Total spent: {total_spent:,} yen")


print("\n===== PAYMENT SUMMARY =====")
print(f"Successful payments: {successful_payments}")
print(f"Total spent: {total_spent:,} yen")