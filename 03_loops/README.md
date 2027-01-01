# 03 - Loops

## Overview

This chapter covers iteration and loop control in Python.
It explores how to automate repetitive tasks, process collections
of data, and solve practical programming problems.

## Learning Objectives

- Understand how loops work in Python.
- Iterate over sequences using for loops.
- Generate integer sequences using range().
- Implement condition-based repetition using while loops.
- Control loop execution using break and continue.
- Understand nested loops and two-dimensional data.
- Use enumerate() and zip() for efficient iteration.
- Understand the else clause in loops.
- Apply iteration techniques to practical problems.

## Topics Covered

| File | Topic | Description |
|------|-------|-------------|
| [01_for_loop.py](01_for_loop.py) | For Loops | Iterate over sequences and collections |
| [02_range.py](02_range.py) | Range | Generate integer sequences |
| [03_while_loop.py](03_while_loop.py) | While Loops | Repeat tasks based on conditions |
| [04_break_continue.py](04_break_continue.py) | Break and Continue | Control loop execution |
| [05_nested_loops.py](05_nested_loops.py) | Nested Loops | Work with multiple levels of iteration |
| [06_enumerate_zip.py](06_enumerate_zip.py) | Enumerate and Zip | Process multiple sequences efficiently |
| [07_loop_else.py](07_loop_else.py) | Loop Else | Handle normal loop completion |
| [08_practice.py](08_practice.py) | Practice Exercises | Solve practical programming problems |

## Key Concepts

### Loop Statements

| Statement | Description |
|-----------|-------------|
| `for` | Iterate over an iterable |
| `while` | Repeat while a condition is true |
| `break` | Exit the current loop |
| `continue` | Skip to the next iteration |
| `else` | Execute when a loop finishes without a break |

### Built-in Functions

| Function | Description |
|----------|-------------|
| `range()` | Generate an integer sequence |
| `enumerate()` | Retrieve an index and an element together |
| `zip()` | Iterate over multiple iterables in parallel |
| `len()` | Return the number of elements |
| `sum()` | Calculate the sum of values |
| `max()` | Find the maximum value |
| `min()` | Find the minimum value |

## Code Examples

### For Loop

```python
for i in range(1, 6):
    print(i)
```

### While Loop

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

### Break and Continue

```python
for number in range(1, 11):
    if number == 3:
        continue

    if number == 8:
        break

    print(number)
```

### Nested Loops

```python
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
```

### Enumerate

```python
languages = ["Python", "JavaScript", "Java"]

for index, language in enumerate(languages, start=1):
    print(f"{index}. {language}")
```

### Zip

```python
names = ["Wai", "Alice", "John"]
scores = [85, 92, 78]

for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

### Loop Else

```python
numbers = [10, 20, 30, 40, 50]
target = 35

for number in numbers:
    if number == target:
        print("Found!")
        break
else:
    print("Not found.")
```

## Practice Exercises

| Exercise | Description |
|----------|-------------|
| FizzBuzz | Apply divisibility rules using loops and conditions |
| Prime Numbers | Find prime numbers using nested loops |
| Student Grade Analysis | Calculate grades, averages, and pass rates |
| TOEIC Study Tracker | Monitor daily and weekly study goals |
| Shopping Cart | Calculate total prices and discounts |
| Number Guessing Game | Implement a game with limited attempts |
| ATM Simulator | Simulate deposits, withdrawals, and balance checks |
| Monthly Expense Tracker | Analyze expenses and remaining budget |

## Introduction to Time Complexity

Understanding loop efficiency is an important step toward
learning algorithms and writing scalable programs.

| Complexity | Name | Example |
|------------|------|---------|
| O(1) | Constant | Accessing a list element by index |
| O(n) | Linear | Iterating through a list |
| O(n²) | Quadratic | Two nested loops over n elements |

### Linear Time Complexity

```python
for i in range(n):
    print(i)
```

### Quadratic Time Complexity

```python
for i in range(n):
    for j in range(n):
        print(i, j)
```

## How to Run

Python 3.10 or later is required for examples using
match-case statements and zip(strict=True).

Run the following commands from the repository root.

```bash
python 03_loops/01_for_loop.py
python 03_loops/02_range.py
python 03_loops/03_while_loop.py
python 03_loops/04_break_continue.py
python 03_loops/05_nested_loops.py
python 03_loops/06_enumerate_zip.py
python 03_loops/07_loop_else.py
python 03_loops/08_practice.py
```

## Key Takeaways

- Loops automate repetitive tasks.
- For loops are useful for iterating over sequences.
- While loops support condition-based repetition.
- Break and continue provide control over loop execution.
- Nested loops help process multidimensional data.
- Enumerate and zip improve code readability.
- Loop else clauses simplify certain search operations.
- Time complexity helps evaluate algorithm efficiency.
- Combining loops and conditions enables practical applications.

## Previous Chapter

[02 - Conditional Statements](../02_conditions/)

## Next Chapter

[04 - Data Structures](../04_data_structures/)