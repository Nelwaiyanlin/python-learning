# Topic: Sets
# Objective: Understand set creation, mathematical set operations,
# duplicate removal, and practical applications in Python.


# Example 1: Create a set
print("=== Example 1: Create a Set ===")

languages = {"Python", "JavaScript", "Java", "C++"}

print(languages)
print(type(languages))


# Example 2: Remove duplicate values automatically
print("\n=== Example 2: Duplicate Removal ===")

numbers = {1, 2, 2, 3, 3, 4, 4, 5}

print(numbers)
print(f"Unique elements: {len(numbers)}")


# Example 3: Create an empty set
print("\n=== Example 3: Empty Set ===")

empty_set = set()
empty_dictionary = {}

print(type(empty_set))
print(type(empty_dictionary))


# Example 4: Convert a list to a set
print("\n=== Example 4: List to Set ===")

numbers = [10, 20, 20, 30, 40, 40, 50]

unique_numbers = set(numbers)

print(f"Original list: {numbers}")
print(f"Unique numbers: {unique_numbers}")
print(f"Sorted unique numbers: {sorted(unique_numbers)}")


# Example 5: Add an element
print("\n=== Example 5: Add ===")

fruits = {"Apple", "Banana", "Orange"}

fruits.add("Mango")

print(fruits)


# Example 6: Add multiple elements
print("\n=== Example 6: Update ===")

languages = {"Python", "Java"}

languages.update(["JavaScript", "C++", "Go"])

print(languages)


# Example 7: Remove an element
print("\n=== Example 7: Remove ===")

fruits = {"Apple", "Banana", "Orange"}

fruits.remove("Banana")

print(fruits)


# Example 8: Discard an element
print("\n=== Example 8: Discard ===")

fruits = {"Apple", "Banana", "Orange"}

fruits.discard("Mango")
fruits.discard("Apple")

print(fruits)


# Example 9: Pop an element
print("\n=== Example 9: Pop ===")

numbers = {10, 20, 30, 40, 50}

removed_item = numbers.pop()

print(f"Removed item: {removed_item}")
print(f"Remaining set: {numbers}")


# Example 10: Clear a set
print("\n=== Example 10: Clear ===")

numbers = {1, 2, 3, 4, 5}

numbers.clear()

print(numbers)


# Example 11: Union
print("\n=== Example 11: Union ===")

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(f"Union: {a | b}")
print(f"Union method: {a.union(b)}")


# Example 12: Intersection
print("\n=== Example 12: Intersection ===")

print(f"Intersection: {a & b}")
print(f"Intersection method: {a.intersection(b)}")


# Example 13: Difference
print("\n=== Example 13: Difference ===")

print(f"A - B: {a - b}")
print(f"B - A: {b - a}")
print(f"Difference method: {a.difference(b)}")


# Example 14: Symmetric difference
print("\n=== Example 14: Symmetric Difference ===")

print(f"Symmetric difference: {a ^ b}")
print(f"Method: {a.symmetric_difference(b)}")


# Example 15: Subset and superset
print("\n=== Example 15: Subset and Superset ===")

a = {1, 2}
b = {1, 2, 3, 4, 5}

print(f"A is a subset of B: {a.issubset(b)}")
print(f"B is a superset of A: {b.issuperset(a)}")

print(f"A <= B: {a <= b}")
print(f"B >= A: {b >= a}")


# Example 16: Disjoint sets
print("\n=== Example 16: Disjoint Sets ===")

a = {1, 2, 3}
b = {4, 5, 6}
c = {3, 4, 5}

print(f"A and B are disjoint: {a.isdisjoint(b)}")
print(f"A and C are disjoint: {a.isdisjoint(c)}")


# Example 17: Membership checking
print("\n=== Example 17: Membership Checking ===")

skills = {"Python", "HTML", "CSS", "JavaScript"}

print(f"Python available: {'Python' in skills}")
print(f"Java available: {'Java' in skills}")
print(f"Rust not available: {'Rust' not in skills}")


# Example 18: Iterate over a set
print("\n=== Example 18: Set Iteration ===")

countries = {"Myanmar", "Japan", "Thailand", "Singapore"}

for country in sorted(countries):
    print(country)


# Example 19: Copy a set
print("\n=== Example 19: Copy a Set ===")

original = {10, 20, 30}
copied = original.copy()

copied.add(40)

print(f"Original set: {original}")
print(f"Copied set: {copied}")


# Example 20: Frozen set
print("\n=== Example 20: Frozen Set ===")

fixed_values = frozenset([1, 2, 3, 4, 5])

print(fixed_values)
print(type(fixed_values))

# Frozen sets cannot be modified after creation.
# fixed_values.add(6) would raise an AttributeError.


# Example 21: Find common programming skills
print("\n=== Example 21: Common Programming Skills ===")

developer_a = {"Python", "HTML", "CSS", "Git"}
developer_b = {"Python", "JavaScript", "Git", "SQL"}

common_skills = developer_a & developer_b
all_skills = developer_a | developer_b

print(f"Common skills: {sorted(common_skills)}")
print(f"All skills: {sorted(all_skills)}")


# Example 22: Job skill gap analysis
print("\n=== Example 22: Skill Gap Analysis ===")

current_skills = {"Python", "HTML", "CSS", "Git"}

required_skills = {
    "Python",
    "JavaScript",
    "Git",
    "SQL",
    "Docker",
    "AWS"
}

matched_skills = current_skills & required_skills
missing_skills = required_skills - current_skills

match_percentage = len(matched_skills) / len(required_skills) * 100

print(f"Current skills: {sorted(current_skills)}")
print(f"Required skills: {sorted(required_skills)}")
print(f"Matched skills: {sorted(matched_skills)}")
print(f"Missing skills: {sorted(missing_skills)}")
print(f"Skill match: {match_percentage:.2f}%")


# Example 23: Travel destination tracker
print("\n=== Example 23: Travel Destination Tracker ===")

visited = {"Tokyo", "Saitama", "Kyoto", "Osaka"}

destinations = {
    "Tokyo",
    "Saitama",
    "Kyoto",
    "Osaka",
    "Hokkaido",
    "Okinawa",
    "Fukuoka"
}

remaining = destinations - visited

print(f"Visited: {sorted(visited)}")
print(f"Remaining destinations: {sorted(remaining)}")
print(f"Remaining count: {len(remaining)}")


# Example 24: Find duplicate values
print("\n=== Example 24: Duplicate Detection ===")

numbers = [10, 20, 30, 20, 40, 50, 10, 60, 30]

seen = set()
duplicates = set()

for number in numbers:
    if number in seen:
        duplicates.add(number)
    else:
        seen.add(number)

print(f"Original list: {numbers}")
print(f"Unique values: {sorted(seen)}")
print(f"Duplicate values: {sorted(duplicates)}")


# Example 25: Unique word counter
print("\n=== Example 25: Unique Word Counter ===")

sentence = "Python is fun and Python is powerful"

words = sentence.lower().split()
unique_words = set(words)

print(f"Original sentence: {sentence}")
print(f"Total words: {len(words)}")
print(f"Unique words: {sorted(unique_words)}")
print(f"Unique word count: {len(unique_words)}")