# Topic: Composition
# Objective: Understand HAS-A relationships,
# object composition, and reusable class design.


# Example 1: Basic composition
print("=== Example 1: Basic Composition ===")


class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        print(f"{self.horsepower} HP engine started.")

    def stop(self):
        print("Engine stopped.")


class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.engine = Engine(horsepower)

    def drive(self):
        self.engine.start()
        print(f"{self.brand} is driving.")

    def park(self):
        print(f"{self.brand} is parked.")
        self.engine.stop()


car = Car("Toyota", 200)

car.drive()
car.park()


# Example 2: Computer components
print("\n=== Example 2: Computer Components ===")


class CPU:
    def __init__(self, model):
        self.model = model

    def process(self):
        print(f"{self.model} is processing data.")


class RAM:
    def __init__(self, capacity):
        self.capacity = capacity

    def load(self):
        print(f"Loading data into {self.capacity} GB RAM.")


class Storage:
    def __init__(self, capacity):
        self.capacity = capacity

    def read(self):
        print(f"Reading data from {self.capacity} GB SSD.")


class Computer:
    def __init__(self, cpu_model, ram_size, storage_size):
        self.cpu = CPU(cpu_model)
        self.ram = RAM(ram_size)
        self.storage = Storage(storage_size)

    def boot(self):
        print("Starting computer...")
        self.storage.read()
        self.ram.load()
        self.cpu.process()
        print("Computer started successfully.")


computer = Computer("Intel Core i7", 16, 512)

computer.boot()


# Example 3: University and students
print("\n=== Example 3: University System ===")


class Student:
    def __init__(self, name, major):
        self.name = name
        self.major = major

    def __str__(self):
        return f"{self.name} - {self.major}"


class University:
    def __init__(self, name):
        self.name = name
        self.students = []

    def enroll(self, student):
        self.students.append(student)

    def show_students(self):
        print(f"University: {self.name}")
        print(f"Total Students: {len(self.students)}")

        for student in self.students:
            print(student)


university = University("Nippon Institute of Technology")

student1 = Student("Wai Yan", "Information and Media Design")
student2 = Student("Alex", "Computer Science")
student3 = Student("Emily", "Mechanical Engineering")

university.enroll(student1)
university.enroll(student2)
university.enroll(student3)

university.show_students()


# Example 4: RPG weapon system
print("\n=== Example 4: RPG Weapon System ===")


class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def __str__(self):
        return f"{self.name} (+{self.damage} ATK)"


class Character:
    def __init__(self, name, base_attack):
        self.name = name
        self.base_attack = base_attack
        self.weapon = None

    def equip_weapon(self, weapon):
        self.weapon = weapon
        print(f"{self.name} equipped {weapon.name}.")

    @property
    def total_attack(self):
        if self.weapon is None:
            return self.base_attack

        return self.base_attack + self.weapon.damage

    def attack(self):
        print(f"{self.name} deals {self.total_attack} damage.")

    def show_status(self):
        print(f"Character: {self.name}")
        print(f"Weapon: {self.weapon}")
        print(f"Total Attack: {self.total_attack}")


sword = Weapon("Iron Sword", 20)
bow = Weapon("Long Bow", 15)
magic_staff = Weapon("Magic Staff", 40)

hero = Character("Wai Yan", 30)

hero.show_status()

hero.equip_weapon(sword)
hero.attack()

hero.equip_weapon(bow)
hero.attack()

hero.equip_weapon(magic_staff)
hero.attack()


# Example 5: Library management system
print("\n=== Example 5: Library Management ===")


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} [{status}]"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_borrowed:
                    print("This book is already borrowed.")
                else:
                    book.is_borrowed = True
                    print(f"You borrowed {book.title}.")
                return

        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_borrowed:
                    book.is_borrowed = False
                    print(f"You returned {book.title}.")
                else:
                    print("This book is already available.")
                return

        print("Book not found.")

    def show_books(self):
        print(f"\n--- {self.name} ---")

        for book in self.books:
            print(book)


library = Library("University Library")

library.add_book(Book("Clean Code", "Robert C. Martin"))
library.add_book(Book("Python Crash Course", "Eric Matthes"))
library.add_book(Book("Atomic Habits", "James Clear"))

library.show_books()

library.borrow_book("Clean Code")
library.show_books()

library.return_book("Clean Code")
library.show_books()


# Example 6: Online shopping system
print("\n=== Example 6: Online Shopping System ===")


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price:,} yen"


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    @property
    def total_price(self):
        return sum(product.price for product in self.products)

    def show_cart(self):
        for product in self.products:
            print(product)

        print(f"Total: {self.total_price:,} yen")


class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = ShoppingCart()

    def add_to_cart(self, product):
        self.cart.add_product(product)

    def show_order(self):
        print(f"Customer: {self.name}")
        self.cart.show_cart()


customer = Customer("Wai Yan")

customer.add_to_cart(Product("Laptop", 150000))
customer.add_to_cart(Product("Mouse", 5000))
customer.add_to_cart(Product("Keyboard", 12000))

customer.show_order()


# Example 7: Interactive RPG equipment system
print("\n=== Example 7: RPG Equipment System ===")


class Equipment:
    def __init__(self, name, attack, defense, price):
        self.name = name
        self.attack = attack
        self.defense = defense
        self.price = price

    def __str__(self):
        return (
            f"{self.name} | "
            f"ATK +{self.attack} | "
            f"DEF +{self.defense} | "
            f"{self.price} Gold"
        )


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_items(self):
        if not self.items:
            print("Inventory is empty.")
            return

        for index, item in enumerate(self.items, 1):
            print(f"{index}. {item}")

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]


class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.base_attack = 20
        self.base_defense = 10
        self.gold = 1000
        self.inventory = Inventory()
        self.equipment = None

    @property
    def attack_power(self):
        if self.equipment is None:
            return self.base_attack

        return self.base_attack + self.equipment.attack

    @property
    def defense_power(self):
        if self.equipment is None:
            return self.base_defense

        return self.base_defense + self.equipment.defense

    def buy(self, item):
        if item.price > self.gold:
            print("Not enough gold.")
            return

        self.gold -= item.price
        self.inventory.add_item(item)

        print(f"You purchased {item.name}.")
        print(f"Remaining Gold: {self.gold}")

    def equip(self, index):
        if not 0 <= index < len(self.inventory):
            print("Invalid item number.")
            return

        self.equipment = self.inventory[index]
        print(f"You equipped {self.equipment.name}.")

    def unequip(self):
        self.equipment = None
        print("Equipment removed.")

    def show_status(self):
        print("\n--- Player Status ---")
        print(f"Name: {self.name}")
        print(f"HP: {self.hp}")
        print(f"Attack: {self.attack_power}")
        print(f"Defense: {self.defense_power}")
        print(f"Gold: {self.gold}")

        if self.equipment:
            print(f"Equipment: {self.equipment.name}")
        else:
            print("Equipment: None")


shop = [
    Equipment("Iron Sword", 20, 0, 200),
    Equipment("Steel Shield", 0, 30, 250),
    Equipment("Magic Staff", 40, 5, 400),
    Equipment("Dragon Armor", 10, 60, 600),
    Equipment("Legendary Sword", 80, 15, 900)
]

player_name = input("Enter your character name: ").strip()

player = Player(player_name or "Hero")

while True:
    print("\n===== RPG MENU =====")
    print("1. Show Player Status")
    print("2. Visit Shop")
    print("3. Show Inventory")
    print("4. Equip Item")
    print("5. Remove Equipment")
    print("6. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        player.show_status()

    elif choice == "2":
        print("\n--- Equipment Shop ---")
        print(f"Your Gold: {player.gold}")

        for index, item in enumerate(shop, 1):
            print(f"{index}. {item}")

        try:
            number = int(input("Select item number: "))

            if 1 <= number <= len(shop):
                player.buy(shop[number - 1])
            else:
                print("Invalid item number.")

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "3":
        print("\n--- Inventory ---")
        player.inventory.show_items()

    elif choice == "4":
        if not player.inventory:
            print("Your inventory is empty.")
            continue

        player.inventory.show_items()

        try:
            number = int(input("Select an item to equip: "))
            player.equip(number - 1)

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "5":
        player.unequip()

    elif choice == "6":
        print("Game finished.")
        break

    else:
        print("Invalid option.")