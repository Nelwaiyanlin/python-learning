# Topic: Magic Methods (Dunder Methods)
# Objective: Understand special methods and operator
# overloading in Python classes.


# Example 1: __str__ method
print("=== Example 1: __str__ Method ===")


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student: {self.name}, Age: {self.age}"


student = Student("Wai Yan", 24)

print(student)
print(str(student))


# Example 2: __repr__ method
print("\n=== Example 2: __repr__ Method ===")


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"{self.name} earns {self.salary:,} yen."

    def __repr__(self):
        return f"Employee({self.name!r}, {self.salary})"


employee = Employee("Wai Yan", 350000)

print(employee)
print(repr(employee))
print([employee])


# Example 3: __len__ method
print("\n=== Example 3: __len__ Method ===")


class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, member):
        self.members.append(member)

    def __len__(self):
        return len(self.members)

    def __str__(self):
        return f"{self.name}: {len(self)} members"


team = Team("Python Developers")

team.add_member("Wai Yan")
team.add_member("Alex")
team.add_member("Emily")

print(team)
print(f"Total Members: {len(team)}")


# Example 4: __add__ method
print("\n=== Example 4: __add__ Method ===")


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y
        )

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x - other.x,
            self.y - other.y
        )

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


vector1 = Vector(3, 5)
vector2 = Vector(2, 4)

print(f"Vector 1: {vector1}")
print(f"Vector 2: {vector2}")
print(f"Addition: {vector1 + vector2}")
print(f"Subtraction: {vector1 - vector2}")


# Example 5: Comparison methods
print("\n=== Example 5: Comparison Methods ===")


class ExamResult:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __eq__(self, other):
        if not isinstance(other, ExamResult):
            return NotImplemented

        return self.score == other.score

    def __lt__(self, other):
        if not isinstance(other, ExamResult):
            return NotImplemented

        return self.score < other.score

    def __gt__(self, other):
        if not isinstance(other, ExamResult):
            return NotImplemented

        return self.score > other.score

    def __str__(self):
        return f"{self.name}: {self.score}"


result1 = ExamResult("Wai Yan", 95)
result2 = ExamResult("Alex", 85)
result3 = ExamResult("Emily", 95)

print(result1 == result2)
print(result1 == result3)
print(result1 > result2)
print(result2 < result3)

results = [result1, result2, result3]

print("\n--- Sorted Results ---")

for result in sorted(results, reverse=True):
    print(result)


# Example 6: __getitem__ and __setitem__
print("\n=== Example 6: Indexing Methods ===")


class Bookshelf:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __getitem__(self, index):
        return self.books[index]

    def __setitem__(self, index, value):
        self.books[index] = value

    def __len__(self):
        return len(self.books)


shelf = Bookshelf()

shelf.add_book("Python Basics")
shelf.add_book("Clean Code")
shelf.add_book("Data Structures")

print(shelf[0])
print(shelf[1])
print(shelf[-1])

shelf[0] = "Advanced Python"

print(f"Updated Book: {shelf[0]}")
print(f"Total Books: {len(shelf)}")


# Example 7: __contains__ method
print("\n=== Example 7: Membership Testing ===")


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def enroll(self, name):
        if name not in self.students:
            self.students.append(name)

    def __contains__(self, name):
        return name in self.students


course = Course("Python Programming")

course.enroll("Wai Yan")
course.enroll("Alex")

print("Wai Yan" in course)
print("Emily" in course)
print("John" not in course)


# Example 8: __call__ method
print("\n=== Example 8: Callable Objects ===")


class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, number):
        return number * self.factor


double = Multiplier(2)
triple = Multiplier(3)

print(double(10))
print(triple(10))
print(double(25))


# Example 9: __bool__ method
print("\n=== Example 9: Boolean Conversion ===")


class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def __bool__(self):
        return self.balance > 0


wallet1 = Wallet(10000)
wallet2 = Wallet(0)

print(bool(wallet1))
print(bool(wallet2))

if wallet1:
    print("Your wallet contains money.")

if not wallet2:
    print("Your wallet is empty.")


# Example 10: Interactive shopping cart
print("\n=== Example 10: Shopping Cart System ===")


class Product:
    def __init__(self, name, price):
        if price <= 0:
            raise ValueError("Price must be positive.")

        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price:,} yen"

    def __repr__(self):
        return f"Product({self.name!r}, {self.price})"

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return self.price < other.price


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)
        print(f"{product.name} added to cart.")

    def remove_product(self, index):
        if 0 <= index < len(self.items):
            removed = self.items.pop(index)
            print(f"{removed.name} removed from cart.")
        else:
            print("Invalid product number.")

    def total_price(self):
        return sum(item.price for item in self.items)

    def sort_by_price(self):
        self.items.sort()
        print("Products sorted by price.")

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __iter__(self):
        return iter(self.items)

    def __contains__(self, product_name):
        return any(
            item.name.lower() == product_name.lower()
            for item in self.items
        )

    def __bool__(self):
        return len(self.items) > 0

    def __str__(self):
        return (
            f"Items: {len(self)} | "
            f"Total: {self.total_price():,} yen"
        )


cart = ShoppingCart()

while True:
    print("\n===== SHOPPING CART =====")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Show Cart")
    print("4. Search Product")
    print("5. Sort by Price")
    print("6. Checkout")
    print("7. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        name = input("Enter product name: ").strip()

        if not name:
            print("Product name cannot be empty.")
            continue

        try:
            price = int(input("Enter price in yen: "))

            product = Product(name, price)
            cart.add_product(product)

        except ValueError:
            print("Please enter a positive integer.")

    elif choice == "2":
        if not cart:
            print("Your cart is empty.")
            continue

        for index, item in enumerate(cart, 1):
            print(f"{index}. {item}")

        try:
            number = int(input("Enter product number: "))
            cart.remove_product(number - 1)

        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "3":
        if not cart:
            print("Your cart is empty.")
            continue

        print("\n--- Your Shopping Cart ---")

        for index, item in enumerate(cart, 1):
            print(f"{index}. {item}")

        print(cart)

    elif choice == "4":
        search_name = input("Enter product name: ").strip()

        if search_name in cart:
            print("Product found!")
        else:
            print("Product not found.")

    elif choice == "5":
        if cart:
            cart.sort_by_price()
        else:
            print("Your cart is empty.")

    elif choice == "6":
        if not cart:
            print("Your cart is empty.")
            continue

        print("\n===== RECEIPT =====")

        for item in cart:
            print(item)

        print(f"Total Items: {len(cart)}")
        print(f"Total Payment: {cart.total_price():,} yen")
        print("Checkout successful!")

        cart = ShoppingCart()

    elif choice == "7":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid option. Please try again.")