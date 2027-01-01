# Topic: Inheritance
# Objective: Understand parent classes, child classes,
# super(), inherited methods, and class relationships.


# Example 1: Basic inheritance
print("=== Example 1: Basic Inheritance ===")


class Animal:
    def eat(self):
        print("The animal is eating.")

    def sleep(self):
        print("The animal is sleeping.")


class Dog(Animal):
    def bark(self):
        print("Woof! Woof!")


dog = Dog()

dog.eat()
dog.sleep()
dog.bark()


# Example 2: Using super()
print("\n=== Example 2: Using super() ===")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, university, major):
        super().__init__(name, age)
        self.university = university
        self.major = major

    def study(self):
        print(f"I study {self.major} at {self.university}.")


student = Student(
    "Wai Yan",
    24,
    "Nippon Institute of Technology",
    "Information and Media Design"
)

student.introduce()
student.study()


# Example 3: RPG character system
print("\n=== Example 3: RPG Character System ===")


class RpgCharacter:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def show_status(self):
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Attack Power: {self.attack_power}")

    def attack(self, target):
        print(f"{self.name} attacks {target.name}!")
        target.take_damage(self.attack_power)

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name} takes {damage} damage.")
        print(f"Remaining HP: {self.hp}")

    def is_alive(self):
        return self.hp > 0


class Dragon(RpgCharacter):
    def __init__(self, name, hp, attack_power, fire_power):
        super().__init__(name, hp, attack_power)
        self.fire_power = fire_power

    def breathe_fire(self, target):
        print(f"{self.name} breathes fire!")
        target.take_damage(self.fire_power)


class Warrior(RpgCharacter):
    def __init__(self, name, hp, attack_power, skill_power):
        super().__init__(name, hp, attack_power)
        self.skill_power = skill_power

    def power_strike(self, target):
        print(f"{self.name} uses Power Strike!")
        target.take_damage(self.skill_power)


dragon = Dragon("Red Dragon", 200, 30, 50)
warrior = Warrior("Wai Yan", 150, 25, 60)

print("\n--- Dragon Status ---")
dragon.show_status()

print("\n--- Warrior Status ---")
warrior.show_status()

print("\n--- Battle Start ---")
warrior.attack(dragon)
dragon.breathe_fire(warrior)
warrior.power_strike(dragon)
dragon.attack(warrior)

print("\n--- Battle Results ---")
print(f"Dragon HP: {dragon.hp}")
print(f"Warrior HP: {warrior.hp}")


# Example 4: Multilevel inheritance
print("\n=== Example 4: Multilevel Inheritance ===")


class Vehicle:
    def start(self):
        print("The vehicle starts.")


class Car(Vehicle):
    def drive(self):
        print("The car is driving.")


class ElectricCar(Car):
    def charge(self):
        print("The battery is charging.")


electric_car = ElectricCar()

electric_car.start()
electric_car.drive()
electric_car.charge()


# Example 5: Checking class relationships
print("\n=== Example 5: Class Relationships ===")

print(isinstance(dragon, Dragon))
print(isinstance(dragon, RpgCharacter))
print(isinstance(dragon, Warrior))

print(issubclass(Dragon, RpgCharacter))
print(issubclass(Warrior, RpgCharacter))
print(issubclass(Dragon, Warrior))


# Example 6: Employee management system
print("\n=== Example 6: Employee Management System ===")


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_information(self):
        print(f"Employee: {self.name}")
        print(f"Monthly Salary: {self.salary:,} yen")

    def annual_salary(self):
        return self.salary * 12


class SoftwareEngineer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def write_code(self):
        print(f"{self.name} writes code in {self.language}.")


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def manage_team(self):
        print(f"{self.name} manages the {self.department} team.")


engineer = SoftwareEngineer("Wai Yan", 350000, "Python")
manager = Manager("Alex", 500000, "Engineering")

engineer.show_information()
engineer.write_code()
print(f"Annual Salary: {engineer.annual_salary():,} yen")

print()

manager.show_information()
manager.manage_team()
print(f"Annual Salary: {manager.annual_salary():,} yen")


# Example 7: Interactive RPG battle
print("\n=== Example 7: Interactive RPG Battle ===")

player_name = input("Enter your character name: ").strip()

player = Warrior(player_name, 150, 25, 60)
enemy = Dragon("Black Dragon", 180, 30, 40)

print(f"\nA wild {enemy.name} appears!")

while player.is_alive() and enemy.is_alive():
    print("\n--- Current Status ---")
    print(f"{player.name} HP: {player.hp}")
    print(f"{enemy.name} HP: {enemy.hp}")

    print("\n1. Normal Attack")
    print("2. Power Strike")
    print("3. Run Away")

    choice = input("Choose an action: ")

    if choice == "1":
        player.attack(enemy)

    elif choice == "2":
        player.power_strike(enemy)

    elif choice == "3":
        print("You escaped from the battle.")
        break

    else:
        print("Invalid action.")
        continue

    if not enemy.is_alive():
        print("\nVictory! You defeated the dragon!")
        break

    enemy.breathe_fire(player)

    if not player.is_alive():
        print("\nGame Over! You were defeated.")
        break