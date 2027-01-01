# Topic: Strings
# Objective: Understand string methods, indexing, and slicing

# Define strings
name = "wai yan lin"
text = "Python Programming"
message = "  Hello World  "

# String methods
print("--- String Methods ---")
print(f"Uppercase: {name.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Title case: {name.title()}")
print(f"Capitalize: {name.capitalize()}")
print(f"Remove spaces: {message.strip()}")

# String length
print("\n--- String Length ---")
print(f"Length: {len(text)}")

# String indexing
print("\n--- String Indexing ---")
print(f"First character: {text[0]}")
print(f"Last character: {text[-1]}")

# String slicing
print("\n--- String Slicing ---")
print(f"First six characters: {text[:6]}")
print(f"Second word: {text[7:]}")
print(f"Reversed string: {text[::-1]}")

# Replace and split
print("\n--- Replace and Split ---")
print(text.replace("Python", "Java"))
print(text.split())

# Search and count
print("\n--- Search and Count ---")
print(f"Position: {text.find('Programming')}")
print(f"Count: {text.count('m')}")

# String concatenation
first_name = "Wai"
last_name = "Yan"

print("\n--- String Concatenation ---")
print(first_name + " " + last_name)

# Membership operators
print("\n--- Membership Operators ---")
print("Python" in text)
print("Java" not in text)