# 04 - Data Structures

## Overview

This chapter explores Python's built-in data structures and their
practical applications in software development.

The exercises cover data storage, manipulation, filtering,
sorting, and analysis through real-world programming scenarios.

## Learning Objectives

- Understand Python's fundamental data structures.
- Create and manipulate lists.
- Understand tuple immutability and unpacking.
- Perform mathematical set operations.
- Manage key-value pairs using dictionaries.
- Work with nested data structures.
- Write readable list comprehensions.
- Sort data using custom keys and lambda expressions.
- Apply data structures to practical programming problems.

## Topics Covered

| File | Topic | Description |
|------|-------|-------------|
| [01_lists.py](01_lists.py) | Lists | Indexing, slicing and list operations |
| [02_list_methods.py](02_list_methods.py) | List Methods | Adding, removing and modifying elements |
| [03_tuples.py](03_tuples.py) | Tuples | Immutable sequences and unpacking |
| [04_sets.py](04_sets.py) | Sets | Unique elements and mathematical set operations |
| [05_dictionaries.py](05_dictionaries.py) | Dictionaries | Key-value pairs and dictionary methods |
| [06_nested_structures.py](06_nested_structures.py) | Nested Structures | Managing complex and hierarchical data |
| [07_list_comprehensions.py](07_list_comprehensions.py) | List Comprehensions | Data transformation and filtering |
| [08_sorting.py](08_sorting.py) | Sorting | Sorting techniques and lambda expressions |
| [09_practice.py](09_practice.py) | Practice Exercises | Practical data processing and applications |

## Data Structure Comparison

| Feature | List | Tuple | Set | Dictionary |
|---------|------|-------|-----|------------|
| Syntax | `[]` | `()` | `{1, 2}` | `{"a": 1}` |
| Mutable | Yes | No | Yes | Yes |
| Ordered | Yes | Yes | No | Yes |
| Duplicates | Allowed | Allowed | Not allowed | Unique keys |
| Access | Index | Index | Membership | Key |
| Slicing | Yes | Yes | No | No |

## Key Concepts

### List Methods

| Method | Description |
|--------|-------------|
| `append()` | Add an element to the end |
| `extend()` | Add multiple elements |
| `insert()` | Insert an element at a specific position |
| `remove()` | Remove the first matching value |
| `pop()` | Remove and return an element |
| `clear()` | Remove all elements |
| `index()` | Find the position of an element |
| `count()` | Count occurrences |
| `sort()` | Sort a list in place |
| `reverse()` | Reverse the current order |
| `copy()` | Create a shallow copy |

### Set Operations

| Operation | Python | Description |
|-----------|--------|-------------|
| Union | `a.union(b)` | All unique elements |
| Intersection | `a & b` | Common elements |
| Difference | `a - b` | Elements only in A |
| Symmetric Difference | `a ^ b` | Elements in exactly one set |
| Subset | `a <= b` | All elements of A belong to B |
| Superset | `a >= b` | A contains all elements of B |

### Dictionary Methods

| Method | Description |
|--------|-------------|
| `get()` | Retrieve a value safely |
| `keys()` | Retrieve dictionary keys |
| `values()` | Retrieve dictionary values |
| `items()` | Retrieve key-value pairs |
| `update()` | Add or update entries |
| `pop()` | Remove and return a value |
| `setdefault()` | Set a default value for a missing key |
| `copy()` | Create a shallow copy |

## Code Examples

### List Slicing

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[:3])
print(numbers[-2:])
print(numbers[::-1])
```

### Tuple Unpacking

```python
student = ("Wai", 24, "Myanmar")

name, age, country = student

print(name)
print(age)
print(country)
```

### Set Operations

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)
```

### Dictionary Iteration

```python
scores = {
    "Python": 90,
    "English": 85,
    "Mathematics": 80
}

for subject, score in scores.items():
    print(f"{subject}: {score}")
```

### Nested Data Structures

```python
students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78}
]

for student in students:
    print(student["name"], student["score"])
```

### List Comprehension

```python
squares = [i ** 2 for i in range(1, 11)]

even_numbers = [
    i for i in range(1, 21)
    if i % 2 == 0
]

print(squares)
print(even_numbers)
```

### Custom Sorting

```python
students = [
    {"name": "Wai", "score": 85},
    {"name": "Alice", "score": 92},
    {"name": "John", "score": 78}
]

ranking = sorted(
    students,
    key=lambda student: student["score"],
    reverse=True
)

print(ranking)
```

## Practice Exercises

| Exercise | Description |
|----------|-------------|
| Duplicate Removal | Remove duplicate values using sets |
| Word Frequency Analysis | Count word occurrences using dictionaries |
| Student Ranking System | Calculate average scores and rank students |
| TOEIC Progress Analysis | Analyze test scores and learning progress |
| Product Filtering | Filter products by budget and availability |
| Monthly Budget Analysis | Analyze expenses and savings |
| Skill Gap Analysis | Compare current and required programming skills |
| Japan Travel Tracker | Track visits to all 47 prefectures of Japan |

## Interactive Applications

### To-Do List Application

- Add tasks
- Display tasks
- Remove tasks
- Clear all tasks

### Inventory Management System

- Register products
- Update inventory quantities
- Search products
- Remove products

### Student Management System

- Register students
- View student records
- Search students
- Update scores
- Delete student records
- Calculate class averages

### Japan Travel Tracker

- Manage all 47 prefectures of Japan
- Record visited prefectures
- Display remaining destinations
- Calculate travel completion percentages
- Remove visited records

These applications currently store data in memory.
Data persistence will be explored in the file handling chapter.

## Time Complexity

Understanding data structure performance helps in selecting
appropriate tools for different programming problems.

| Operation | List | Tuple | Set | Dictionary |
|-----------|------|-------|-----|------------|
| Index access | O(1) | O(1) | N/A | N/A |
| Key lookup | N/A | N/A | N/A | O(1) |
| Membership test | O(n) | O(n) | O(1) | O(1) |
| Iteration | O(n) | O(n) | O(n) | O(n) |

Set and dictionary lookup complexities represent average-case
performance. Dictionary membership tests check keys.

## How to Run

Python 3.10 or later is required for all examples.

Run the following commands from the repository root.

```bash
python 04_data_structures/01_lists.py
python 04_data_structures/02_list_methods.py
python 04_data_structures/03_tuples.py
python 04_data_structures/04_sets.py
python 04_data_structures/05_dictionaries.py
python 04_data_structures/06_nested_structures.py
python 04_data_structures/07_list_comprehensions.py
python 04_data_structures/08_sorting.py
python 04_data_structures/09_practice.py
```

## Key Takeaways

- Lists provide flexible and ordered data storage.
- Tuples prevent reassignment of individual elements.
- Sets provide efficient membership testing and duplicate removal.
- Dictionaries organize data into key-value pairs.
- Nested data structures represent complex information.
- Comprehensions simplify data transformation and filtering.
- Custom sorting enables flexible ranking systems.
- Choosing appropriate data structures improves efficiency.
- Combining multiple data structures enables practical applications.

## Previous Chapter

[03 - Loops](../03_loops/)

## Next Chapter

[05 - Functions](../05_functions/)