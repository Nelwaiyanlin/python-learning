# Topic: Type Conversion
# Objective: Understand how to convert between Python data types

# String to integer
number_str = "100"
number_int = int(number_str)

print("--- String to Integer ---")
print(number_int)
print(type(number_int))

# Integer to float
number_float = float(number_int)

print("\n--- Integer to Float ---")
print(number_float)
print(type(number_float))

# Float to integer
price = 99.99
price_int = int(price)

print("\n--- Float to Integer ---")
print(price_int)
print(type(price_int))

# Integer to string
age = 24
age_str = str(age)

print("\n--- Integer to String ---")
print(age_str)
print(type(age_str))

# Boolean conversion
print("\n--- Boolean Conversion ---")
print(bool(0))
print(bool(1))
print(bool(-1))
print(bool(""))
print(bool("Hello"))
print(bool("False"))