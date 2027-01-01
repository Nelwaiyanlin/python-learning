# Topic: Encapsulation
# Objective: Understand public, protected, and private
# attributes, getters, setters, and data validation.


# Example 1: Public attributes
print("=== Example 1: Public Attributes ===")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


person = Person("Wai Yan", 24)

print(f"Name: {person.name}")
print(f"Age: {person.age}")

# Public attributes can be modified directly
person.age = 25

print(f"Updated Age: {person.age}")


# Example 2: Protected attributes
print("\n=== Example 2: Protected Attributes ===")


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    def show_salary(self):
        print(f"Monthly Salary: {self._salary:,} yen")


class Engineer(Employee):
    def annual_salary(self):
        return self._salary * 12


engineer = Engineer("Wai Yan", 350000)

engineer.show_salary()
print(f"Annual Salary: {engineer.annual_salary():,} yen")


# Example 3: Private attributes
print("\n=== Example 3: Private Attributes ===")


class BankAccount:
    def __init__(self, owner, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance


account = BankAccount("Wai Yan", 100000)

print(f"Owner: {account.owner}")
print(f"Balance: {account.get_balance():,} yen")

# Direct access raises an AttributeError
# print(account.__balance)


# Example 4: Getters and setters
print("\n=== Example 4: Getters and Setters ===")


class Student:
    def __init__(self, name, score):
        self.name = name
        self.set_score(score)

    def get_score(self):
        return self.__score

    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            raise ValueError("Score must be between 0 and 100.")


student = Student("Wai Yan", 85)

print(f"Original Score: {student.get_score()}")

student.set_score(95)

print(f"Updated Score: {student.get_score()}")

try:
    student.set_score(150)
except ValueError as error:
    print(f"Error: {error}")

print(f"Current Score: {student.get_score()}")


# Example 5: RPG character HP management
print("\n=== Example 5: RPG Character HP Management ===")


class RpgCharacter:
    def __init__(self, name, max_hp):
        if max_hp <= 0:
            raise ValueError("Maximum HP must be positive.")

        self.name = name
        self.__max_hp = max_hp
        self.__hp = max_hp

    def get_hp(self):
        return self.__hp

    def take_damage(self, damage):
        if damage <= 0:
            print("Invalid damage.")
            return

        self.__hp = max(0, self.__hp - damage)
        print(f"{self.name} takes {damage} damage.")

    def heal(self, amount):
        if amount <= 0:
            print("Invalid healing amount.")
            return

        self.__hp = min(self.__max_hp, self.__hp + amount)
        print(f"{self.name} uses a healing potion.")

    def show_status(self):
        print(f"{self.name} HP: {self.__hp}/{self.__max_hp}")


hero = RpgCharacter("Knight", 100)

hero.show_status()

hero.take_damage(40)
hero.show_status()

hero.heal(20)
hero.show_status()

hero.heal(100)
hero.show_status()

hero.take_damage(200)
hero.show_status()


# Example 6: TOEIC score management
print("\n=== Example 6: TOEIC Score Management ===")


class ToeicScore:
    def __init__(self, listening, reading):
        self.set_listening(listening)
        self.set_reading(reading)

    def set_listening(self, score):
        if 5 <= score <= 495 and score % 5 == 0:
            self.__listening = score
        else:
            raise ValueError("Invalid listening score.")

    def set_reading(self, score):
        if 5 <= score <= 495 and score % 5 == 0:
            self.__reading = score
        else:
            raise ValueError("Invalid reading score.")

    def get_total_score(self):
        return self.__listening + self.__reading

    def show_result(self):
        total = self.get_total_score()
        target = 900

        print(f"Listening: {self.__listening}")
        print(f"Reading: {self.__reading}")
        print(f"Total Score: {total}")

        if total >= target:
            print("Target achieved!")
        else:
            print(f"Remaining Points: {target - total}")


toeic = ToeicScore(430, 340)

toeic.show_result()

print("\n--- Updated TOEIC Score ---")

toeic.set_listening(470)
toeic.set_reading(435)

toeic.show_result()


# Example 7: Interactive banking simulation
print("\n=== Example 7: Banking Simulation ===")


class SavingsAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        self.__balance = balance
        self.__history = []

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return

        self.__balance += amount
        self.__history.append(f"Deposit: +{amount:,} yen")

        print("Deposit successful.")
        print(f"Balance: {self.__balance:,} yen")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if amount > self.__balance:
            print("Insufficient balance.")
            return

        self.__balance -= amount
        self.__history.append(f"Withdrawal: -{amount:,} yen")

        print("Withdrawal successful.")
        print(f"Balance: {self.__balance:,} yen")

    def show_history(self):
        print("\n--- Transaction History ---")

        if not self.__history:
            print("No transactions yet.")
            return

        for index, transaction in enumerate(self.__history, 1):
            print(f"{index}. {transaction}")

    def show_account(self):
        print("\n--- Account Information ---")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.__balance:,} yen")


owner_name = input("Enter your name: ").strip()

bank = SavingsAccount(owner_name, 100000)

while True:
    print("\n===== BANK MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction History")
    print("5. Exit")

    choice = input("Select an option: ").strip()

    match choice:
        case "1":
            bank.show_account()

        case "2":
            try:
                amount = int(input("Enter deposit amount: "))
                bank.deposit(amount)
            except ValueError:
                print("Please enter a valid integer.")

        case "3":
            try:
                amount = int(input("Enter withdrawal amount: "))
                bank.withdraw(amount)
            except ValueError:
                print("Please enter a valid integer.")

        case "4":
            bank.show_history()

        case "5":
            print("Thank you for using our banking system.")
            break

        case _:
            print("Invalid option. Please try again.")