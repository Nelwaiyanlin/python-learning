# Topic: Operators
# Objective: Understand arithmetic, comparison, and logical operators

# Define variables
a = 10
b = 3

# Arithmetic operators
print("--- Arithmetic Operators ---")
print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division: {a / b:.2f}")
print(f"Floor division: {a // b}")
print(f"Modulus: {a % b}")
print(f"Exponentiation: {a ** b}")

# Comparison operators
print("\n--- Comparison Operators ---")
print(f"a == b: {a == b}")
print(f"a != b: {a != b}")
print(f"a > b: {a > b}")
print(f"a < b: {a < b}")
print(f"a >= b: {a >= b}")
print(f"a <= b: {a <= b}")

# Logical operators
print("\n--- Logical Operators ---")
print(f"AND: {a > 5 and b < 5}")
print(f"OR: {a < 5 or b < 5}")
print(f"NOT: {not (a > b)}")