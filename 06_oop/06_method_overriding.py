# Topic: Method Overriding
# Objective: Understand how child classes redefine
# inherited methods and extend parent class behavior.


# Example 1: Basic method overriding
print("=== Example 1: Basic Method Overriding ===")


class Animal:
    def make_sound(self):
        print("The animal makes a sound.")


class Dog(Animal):
    def make_sound(self):
        print("Woof! Woof!")


class Cat(Animal):
    def make_sound(self):
        print("Meow! Meow!")


class Cow(Animal):
    def make_sound(self):
        print("Moo!")


animal = Animal()
dog = Dog()
cat = Cat()
cow = Cow()

animal.make_sound()
dog.make_sound()
cat.make_sound()
cow.make_sound()


# Example 2: Using super() with overridden methods
print("\n=== Example 2: Using super() ===")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, university):
        super().__init__(name, age)
        self.university = university

    def introduce(self):
        super().introduce()
        print(f"I study at {self.university}.")


student = Student(
    "Wai Yan",
    24,
    "Nippon Institute of Technology"
)

student.introduce()


# Example 3: Vehicle system
print("\n=== Example 3: Vehicle System ===")


class Vehicle:
    def move(self):
        print("The vehicle is moving.")


class Car(Vehicle):
    def move(self):
        print("The car is driving on the road.")


class Airplane(Vehicle):
    def move(self):
        print("The airplane is flying in the sky.")


class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on the water.")


vehicles = [Car(), Airplane(), Boat()]

for vehicle in vehicles:
    vehicle.move()


# Example 4: Employee salary calculation
print("\n=== Example 4: Salary Calculation ===")


class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary * 12


class Engineer(Employee):
    def calculate_salary(self):
        bonus = 500000
        return super().calculate_salary() + bonus


class Manager(Employee):
    def calculate_salary(self):
        bonus = 1000000
        return super().calculate_salary() + bonus


employees = [
    Employee("John", 250000),
    Engineer("Wai Yan", 350000),
    Manager("Alex", 500000)
]

for employee in employees:
    print(f"Name: {employee.name}")
    print(f"Annual Salary: {employee.calculate_salary():,} yen")
    print()


# Example 5: Shape area calculation
print("=== Example 5: Shape Area Calculation ===")


class Shape:
    def calculate_area(self):
        raise NotImplementedError(
            "Child classes must implement calculate_area()."
        )


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return self.base * self.height / 2


rectangle = Rectangle(10, 5)
triangle = Triangle(10, 5)

print(f"Rectangle Area: {rectangle.calculate_area()}")
print(f"Triangle Area: {triangle.calculate_area()}")


# Example 6: RPG battle system
print("\n=== Example 6: RPG Battle System ===")


class RpgCharacter:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def attack(self, target):
        print(f"{self.name} performs a normal attack!")
        target.take_damage(self.attack_power)

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name} takes {damage} damage.")
        print(f"Remaining HP: {self.hp}")

    def show_status(self):
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Attack Power: {self.attack_power}")

    def is_alive(self):
        return self.hp > 0


class Warrior(RpgCharacter):
    def attack(self, target):
        print(f"{self.name} swings a powerful sword!")
        damage = self.attack_power + 10
        target.take_damage(damage)


class Dragon(RpgCharacter):
    def attack(self, target):
        print(f"{self.name} breathes fire!")
        damage = self.attack_power + 20
        target.take_damage(damage)


class Mage(RpgCharacter):
    def attack(self, target):
        print(f"{self.name} casts a magic spell!")
        damage = self.attack_power + 15
        target.take_damage(damage)


class Archer(RpgCharacter):
    def attack(self, target):
        print(f"{self.name} shoots an arrow!")
        damage = self.attack_power + 5
        target.take_damage(damage)


warrior = Warrior("Knight", 150, 30)
dragon = Dragon("Red Dragon", 300, 25)
mage = Mage("Wizard", 100, 35)
archer = Archer("Hunter", 120, 25)

heroes = [warrior, mage, archer]

for hero in heroes:
    hero.attack(dragon)
    print()

dragon.attack(warrior)


# Example 7: Interactive RPG game
print("\n=== Example 7: Interactive RPG Game ===")

player_name = input("Enter your character name: ").strip()

print("\nChoose your character class:")
print("1. Warrior")
print("2. Mage")
print("3. Archer")

choice = input("Enter your choice: ")

match choice:
    case "1":
        player = Warrior(player_name, 180, 35)

    case "2":
        player = Mage(player_name, 120, 50)

    case "3":
        player = Archer(player_name, 150, 45)

    case _:
        print("Invalid choice. Warrior selected by default.")
        player = Warrior(player_name, 180, 35)

enemy = Dragon("Black Dragon", 200, 20)

print("\n--- Player Status ---")
player.show_status()

print("\n--- Enemy Status ---")
enemy.show_status()

print("\n=== Battle Start ===")

turn = 1

while player.is_alive() and enemy.is_alive():
    print(f"\n--- Turn {turn} ---")

    input("Press Enter to attack...")

    player.attack(enemy)

    if not enemy.is_alive():
        print("\nVictory! You defeated the dragon!")
        break

    enemy.attack(player)

    if not player.is_alive():
        print("\nGame Over! You were defeated.")
        break

    turn += 1

print("\n=== Battle Results ===")
print(f"Player HP: {player.hp}")
print(f"Enemy HP: {enemy.hp}")
print(f"Total Turns: {turn}")