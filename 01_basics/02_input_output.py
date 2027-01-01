# Topic: Input and Output
# Objective: Practice user input, type conversion, and formatted output

# Get user information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
country = input("Enter your country: ")
dream_job = input("Enter your dream job: ")

# Calculate future age
future_age = age + 4

# Display user profile
print("\n--- My Profile ---")
print(f"Hello, my name is {name}.")
print(f"I am {age} years old.")
print(f"I am from {country}.")
print(f"My dream job is {dream_job}.")
print(f"In 4 years, I will be {future_age} years old.")