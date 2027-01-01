# 02 - Conditional Statements

## Overview

This chapter covers conditional statements in Python and how to control program flow based on different conditions.

## Learning Objectives

- Understand conditional statements.
- Implement decision-making logic.
- Combine multiple conditions.
- Use nested conditional statements.
- Write concise conditional expressions.
- Understand structural pattern matching.
- Apply conditional logic to practical problems.

## Topics Covered

| File | Topic | Description |
|------|-------|-------------|
| [01_if_statement.py](01_if_statement.py) | If Statement | Execute code when a condition is true |
| [02_if_else.py](02_if_else.py) | If-Else | Choose between two outcomes |
| [03_if_elif_else.py](03_if_elif_else.py) | If-Elif-Else | Handle multiple conditions |
| [04_nested_if.py](04_nested_if.py) | Nested If | Evaluate conditions within conditions |
| [05_logical_conditions.py](05_logical_conditions.py) | Logical Conditions | Combine conditions using logical operators |
| [06_ternary_operator.py](06_ternary_operator.py) | Ternary Operator | Write concise conditional expressions |
| [07_match_case.py](07_match_case.py) | Match Case | Implement structural pattern matching |
| [08_practice.py](08_practice.py) | Practice Exercises | Apply conditional logic to practical scenarios |

## Key Concepts

### Comparison Operators

| Operator | Meaning |
|----------|---------|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

### Logical Operators

| Operator | Meaning |
|----------|---------|
| `and` | Both conditions must be true |
| `or` | At least one condition must be true |
| `not` | Reverse the Boolean result |

## Code Examples

### If-Elif-Else

```python
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Below B")
```

### Ternary Operator

```python
score = 75
result = "Pass" if score >= 60 else "Fail"

print(result)
```

### Match Case

```python
command = "start"

match command:
    case "start":
        print("Starting the program.")
    case "stop":
        print("Stopping the program.")
    case _:
        print("Invalid command.")
```

## Practice Exercises

| Exercise | Description |
|----------|-------------|
| Grade Evaluation | Determine grades based on exam scores |
| TOEIC Goal Checker | Calculate remaining points toward a target |
| Scholarship Eligibility | Evaluate fictional eligibility requirements |
| Shopping Discount Calculator | Calculate discounts and shipping fees |
| ATM Simulator | Simulate balance checks, deposits, and withdrawals |

## How to Run

Python 3.10 or later is required for match-case statements.

Run the following commands from the repository root.

```bash
python 02_conditions/01_if_statement.py
python 02_conditions/02_if_else.py
python 02_conditions/03_if_elif_else.py
python 02_conditions/04_nested_if.py
python 02_conditions/05_logical_conditions.py
python 02_conditions/06_ternary_operator.py
python 02_conditions/07_match_case.py
python 02_conditions/08_practice.py
```

## Key Takeaways

- Conditional statements control program flow.
- The order of conditions affects the result.
- Logical operators help combine multiple conditions.
- Nested conditions support more complex decisions.
- Ternary operators simplify small conditional expressions.
- Match-case statements provide a structured way to handle multiple patterns.
- Input validation helps prevent incorrect results.

## Previous Chapter

[01 - Python Basics](../01_basics/)

## Next Chapter

[03 - Loops](../03_loops/)