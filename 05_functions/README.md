# 05 - Functions

## Overview

This chapter explores Python functions, from basic function
definitions to advanced concepts such as recursion, closures,
higher-order functions, and decorators.

The main objective is to develop reusable, maintainable,
and well-structured Python programs.

## Learning Objectives

- Define and call reusable functions.
- Understand parameters and arguments.
- Return single and multiple values.
- Use default and variable-length arguments.
- Understand variable scope and the LEGB rule.
- Apply lambda expressions to data processing.
- Implement recursive algorithms.
- Use higher-order functions and callbacks.
- Understand closures and decorators.
- Build modular applications using functions.

## Topics Covered

| File | Topic | Description |
|------|-------|-------------|
| [01_functions.py](01_functions.py) | Functions | Function definitions and code reusability |
| [02_parameters.py](02_parameters.py) | Parameters | Positional and keyword arguments |
| [03_return.py](03_return.py) | Return Values | Single, multiple, and early returns |
| [04_default_arguments.py](04_default_arguments.py) | Default Arguments | Optional parameters and default values |
| [05_args_kwargs.py](05_args_kwargs.py) | Variable-Length Arguments | Flexible arguments and unpacking |
| [06_scope.py](06_scope.py) | Variable Scope | LEGB rule, global, nonlocal, and closures |
| [07_lambda.py](07_lambda.py) | Lambda Functions | Anonymous functions and data processing |
| [08_recursion.py](08_recursion.py) | Recursion | Recursive algorithms and base cases |
| [09_higher_order_functions.py](09_higher_order_functions.py) | Higher-Order Functions | Callbacks, decorators, and function composition |
| [10_practice.py](10_practice.py) | Practice Exercises | Practical applications of Python functions |

## Key Concepts

### Function Fundamentals

| Keyword | Description |
|---------|-------------|
| `def` | Define a function |
| `return` | Return a value and exit a function |
| `lambda` | Create an anonymous function |
| `global` | Access and reassign a global variable |
| `nonlocal` | Reassign a variable in an enclosing function |
| `pass` | Provide a placeholder statement |

### Types of Arguments

| Argument Type | Example |
|---------------|---------|
| Positional | `greet("Wai")` |
| Keyword | `greet(name="Wai")` |
| Default | `def greet(name="Guest")` |
| Variable-length positional | `def add(*args)` |
| Variable-length keyword | `def profile(**kwargs)` |
| Positional-only | `def calculate(a, b, /)` |
| Keyword-only | `def register(*, name)` |

### Variable Scope - LEGB Rule

| Scope | Description |
|-------|-------------|
| Local | Variables inside the current function |
| Enclosing | Variables in enclosing functions |
| Global | Variables defined at the module level |
| Built-in | Names provided by Python |

### Functional Programming Tools

| Function | Description |
|----------|-------------|
| `map()` | Apply a function to each element |
| `filter()` | Select elements that satisfy a condition |
| `reduce()` | Combine elements into a single result |
| `sorted()` | Sort data using a custom key |
| `max()` | Find the maximum element using a key |
| `min()` | Find the minimum element using a key |

## Code Examples

### Basic Function

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Wai Yan"))
```

### Multiple Return Values

```python
def calculate(a, b):
    return a + b, a - b, a * b

total, difference, product = calculate(10, 5)

print(total, difference, product)
```

### Default Arguments

```python
def calculate_power(base, exponent=2):
    return base ** exponent

print(calculate_power(5))
print(calculate_power(5, 3))
```

### Variable-Length Arguments

```python
def calculate_total(*numbers):
    return sum(numbers)

print(calculate_total(10, 20, 30, 40))
```

### Keyword Arguments

```python
def display_profile(**information):
    for key, value in information.items():
        print(f"{key}: {value}")

display_profile(
    name="Wai",
    country="Myanmar",
    language="Python"
)
```

### Lambda Functions

```python
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))

print(squares)
```

### Recursion

```python
def factorial(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer.")

    if n <= 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

### Higher-Order Functions

```python
def apply_function(func, value):
    return func(value)

def square(number):
    return number ** 2

print(apply_function(square, 5))
```

### Closures

```python
def create_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply

double = create_multiplier(2)

print(double(10))
```

### Decorators

```python
from functools import wraps

def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)

    return wrapper

@log_function
def greet(name):
    return f"Hello, {name}!"

print(greet("Python"))
```

## Practice Exercises

| Exercise | Description |
|----------|-------------|
| Calculator | Perform arithmetic operations using functions |
| Student Score Analyzer | Analyze scores using variable-length arguments |
| User Profile Management | Manage user information using keyword arguments |
| TOEIC Goal Tracker | Calculate progress toward a target score |
| Recursive Factorial | Implement a mathematical recursive function |
| Product Ranking | Sort products using custom sorting keys |
| Savings Tracker | Maintain state using closures |
| Execution Time Measurement | Measure performance using decorators |
| Data Processing Pipeline | Apply multiple functions in sequence |
| Study Management Application | Manage and analyze study records |

## Interactive Applications

### Calculator Application

- Addition and subtraction
- Multiplication and division
- Input validation
- Division-by-zero handling
- Calculation history in the advanced version

### Student Grade Management System

- Register multiple subject scores
- Calculate average scores
- Determine letter grades
- Display academic reports
- Validate user input

### Shopping Calculator

- Calculate product subtotals
- Apply membership discounts
- Calculate shipping fees
- Display order summaries

### Bank Account Simulator

- Check account balance
- Deposit and withdraw funds
- Validate transaction amounts
- Maintain account state using closures

### Recursion Calculator

- Factorial calculation
- Fibonacci sequence
- Sum of natural numbers
- Digit sum calculation
- String reversal
- Palindrome checking
- Greatest common divisor calculation

### Study Management Application

- Add study records
- Display study history
- Search records by subject
- Calculate study statistics
- Rank subjects by study time
- Track progress toward a weekly goal
- Delete study records
- Update weekly goals

These applications currently store data in memory.
Persistent storage will be explored in the file handling chapter.

## Recursion and Time Complexity

| Algorithm | Time Complexity |
|-----------|-----------------|
| Recursive Sum | O(n) |
| Factorial | O(n) recursive calls |
| Naive Recursive Fibonacci | O(2^n) upper bound |
| Linear Search | O(n) |
| Binary Search | O(log n) |

## Best Practices

- Use descriptive function names.
- Keep functions focused on a single responsibility.
- Avoid unnecessary global variables.
- Use return values for reusable calculations.
- Avoid mutable default arguments.
- Add docstrings to explain function behavior.
- Use type hints to improve readability.
- Handle invalid input appropriately.
- Avoid unnecessary recursion.
- Separate application logic from user interaction.

## How to Run

Python 3.10 or later is recommended and required
for examples using match-case statements.

Run the following commands from the repository root.

```bash
python 05_functions/01_functions.py
python 05_functions/02_parameters.py
python 05_functions/03_return.py
python 05_functions/04_default_arguments.py
python 05_functions/05_args_kwargs.py
python 05_functions/06_scope.py
python 05_functions/07_lambda.py
python 05_functions/08_recursion.py
python 05_functions/09_higher_order_functions.py
python 05_functions/10_practice.py
```

## Key Takeaways

- Functions improve code organization and reusability.
- Parameters make functions flexible.
- Return values allow functions to work together.
- Variable scope controls name visibility.
- Closures preserve state between function calls.
- Lambda expressions simplify small operations.
- Recursion can solve problems by reducing them
  into smaller subproblems.
- Higher-order functions support flexible program design.
- Decorators extend function behavior.
- Modular programming improves maintainability.

## Previous Chapter

[04 - Data Structures](../04_data_structures/)

## Next Chapter

[06 - Object-Oriented Programming](../06_oop/)