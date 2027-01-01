# Topic: Recursion
# Objective: Understand recursive functions, base cases,
# recursive calls, and practical algorithmic applications.


# Example 1: Basic countdown
print("=== Example 1: Countdown ===")


def countdown(n):
    if n <= 0:
        print("Start!")
        return

    print(n)
    countdown(n - 1)


countdown(5)


# Example 2: Count upward
print("\n=== Example 2: Count Up ===")


def count_up(n):
    if n <= 0:
        return

    count_up(n - 1)
    print(n)


count_up(5)


# Example 3: Sum of natural numbers
print("\n=== Example 3: Recursive Sum ===")


def recursive_sum(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer.")

    if n == 0:
        return 0

    return n + recursive_sum(n - 1)


print(f"Sum from 1 to 10: {recursive_sum(10)}")
print(f"Sum from 1 to 100: {recursive_sum(100)}")


# Example 4: Factorial
print("\n=== Example 4: Factorial ===")


def factorial(n):
    if n < 0:
        raise ValueError("Factorial requires a non-negative integer.")

    if n <= 1:
        return 1

    return n * factorial(n - 1)


print(f"0! = {factorial(0)}")
print(f"5! = {factorial(5)}")
print(f"7! = {factorial(7)}")
print(f"10! = {factorial(10)}")


# Example 5: Fibonacci sequence
print("\n=== Example 5: Fibonacci Sequence ===")


def fibonacci(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer.")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


for i in range(11):
    print(f"F({i}) = {fibonacci(i)}")


# Example 6: Power calculation
print("\n=== Example 6: Power Calculation ===")


def power(base, exponent):
    if exponent < 0:
        raise ValueError("Expected a non-negative exponent.")

    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)


print(f"2^5 = {power(2, 5)}")
print(f"3^4 = {power(3, 4)}")
print(f"5^3 = {power(5, 3)}")


# Example 7: Sum of digits
print("\n=== Example 7: Sum of Digits ===")


def sum_digits(number):
    number = abs(number)

    if number < 10:
        return number

    return number % 10 + sum_digits(number // 10)


print(f"12345: {sum_digits(12345)}")
print(f"9876: {sum_digits(9876)}")


# Example 8: Count digits
print("\n=== Example 8: Count Digits ===")


def count_digits(number):
    number = abs(number)

    if number < 10:
        return 1

    return 1 + count_digits(number // 10)


print(f"12345 has {count_digits(12345)} digits.")
print(f"2027 has {count_digits(2027)} digits.")


# Example 9: Reverse a string
print("\n=== Example 9: Reverse String ===")


def reverse_string(text):
    if len(text) <= 1:
        return text

    return reverse_string(text[1:]) + text[0]


print(reverse_string("Python"))
print(reverse_string("Wai Yan"))


# Example 10: Palindrome checker
print("\n=== Example 10: Palindrome Checker ===")


def is_palindrome(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


print(f"level: {is_palindrome('level')}")
print(f"madam: {is_palindrome('madam')}")
print(f"python: {is_palindrome('python')}")


# Example 11: Sum of list elements
print("\n=== Example 11: Recursive List Sum ===")


def list_sum(numbers, index=0):
    if index >= len(numbers):
        return 0

    return numbers[index] + list_sum(numbers, index + 1)


numbers = [10, 20, 30, 40, 50]

print(f"Total: {list_sum(numbers)}")


# Example 12: Find maximum value
print("\n=== Example 12: Maximum Value ===")


def find_max(numbers, index=0):
    if not numbers:
        return None

    if index == len(numbers) - 1:
        return numbers[index]

    remaining_max = find_max(numbers, index + 1)

    return max(numbers[index], remaining_max)


scores = [85, 92, 78, 88, 95, 67]

print(f"Maximum score: {find_max(scores)}")


# Example 13: Count occurrences
print("\n=== Example 13: Count Occurrences ===")


def count_occurrences(numbers, target, index=0):
    if index >= len(numbers):
        return 0

    current = 1 if numbers[index] == target else 0

    return current + count_occurrences(
        numbers, target, index + 1
    )


numbers = [1, 2, 3, 2, 4, 2, 5]

print(f"Occurrences of 2: {count_occurrences(numbers, 2)}")


# Example 14: Recursive linear search
print("\n=== Example 14: Linear Search ===")


def linear_search(numbers, target, index=0):
    if index >= len(numbers):
        return -1

    if numbers[index] == target:
        return index

    return linear_search(numbers, target, index + 1)


numbers = [15, 30, 45, 60, 75]

print(f"Index of 45: {linear_search(numbers, 45)}")
print(f"Index of 100: {linear_search(numbers, 100)}")


# Example 15: Recursive binary search
print("\n=== Example 15: Binary Search ===")


def binary_search(numbers, target, left, right):
    if left > right:
        return -1

    middle = (left + right) // 2

    if numbers[middle] == target:
        return middle

    if target < numbers[middle]:
        return binary_search(
            numbers, target, left, middle - 1
        )

    return binary_search(
        numbers, target, middle + 1, right
    )


# Binary search requires sorted data.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

target = 70

result = binary_search(numbers, target, 0, len(numbers) - 1)

print(f"Target: {target}")
print(f"Index: {result}")


# Example 16: Greatest common divisor
print("\n=== Example 16: Greatest Common Divisor ===")


def gcd(a, b):
    if b == 0:
        return abs(a)

    return gcd(b, a % b)


print(f"GCD of 48 and 18: {gcd(48, 18)}")
print(f"GCD of 100 and 75: {gcd(100, 75)}")


# Example 17: Flatten a nested list
print("\n=== Example 17: Flatten Nested Lists ===")


def flatten_list(items):
    result = []

    for item in items:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result


nested_numbers = [1, [2, 3], [4, [5, 6]], 7]

print(f"Original: {nested_numbers}")
print(f"Flattened: {flatten_list(nested_numbers)}")


# Example 18: Recursive triangle pattern
print("\n=== Example 18: Triangle Pattern ===")


def print_triangle(height):
    if height <= 0:
        return

    print_triangle(height - 1)

    print("*" * height)


print_triangle(5)


# Example 19: Recursive nested dictionary traversal
print("\n=== Example 19: Nested Dictionary Traversal ===")


def display_dictionary(data, level=0):
    for key, value in data.items():
        indentation = "    " * level

        if isinstance(value, dict):
            print(f"{indentation}{key}:")
            display_dictionary(value, level + 1)
        else:
            print(f"{indentation}{key}: {value}")


profile = {
    "name": "Wai Yan",
    "education": {
        "university": "Nippon Institute of Technology",
        "major": "Information Technology"
    },
    "goals": {
        "career": "Software Engineer",
        "english": {
            "current_toeic": 770,
            "target_toeic": 900
        }
    }
}

display_dictionary(profile)


# Example 20: Recursion vs iteration
print("\n=== Example 20: Recursion vs Iteration ===")


def iterative_factorial(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer.")

    result = 1

    for number in range(1, n + 1):
        result *= number

    return result


number = 6

recursive_result = factorial(number)
iterative_result = iterative_factorial(number)

print(f"Recursive result: {recursive_result}")
print(f"Iterative result: {iterative_result}")
print(f"Same result: {recursive_result == iterative_result}")


# Example 21: Interactive recursion calculator
print("\n=== Example 21: Recursion Calculator ===")


def show_menu():
    print("\n--- Recursion Calculator ---")
    print("1. Factorial")
    print("2. Fibonacci number")
    print("3. Sum of natural numbers")
    print("4. Sum of digits")
    print("5. Reverse a string")
    print("6. Palindrome checker")
    print("7. Greatest common divisor")
    print("8. Exit")


def main():
    """Run the interactive recursion calculator."""
    while True:
        show_menu()

        choice = input("Select an option: ").strip()

        try:
            match choice:
                case "1":
                    n = int(input("Enter a number (0-100): "))

                    if not 0 <= n <= 100:
                        print("Invalid number.")
                        continue

                    print(f"Factorial: {factorial(n)}")

                case "2":
                    n = int(input("Enter a number (0-30): "))

                    if not 0 <= n <= 30:
                        print("Invalid number.")
                        continue

                    print(f"Fibonacci number: {fibonacci(n)}")

                case "3":
                    n = int(input("Enter a number (0-500): "))

                    if not 0 <= n <= 500:
                        print("Invalid number.")
                        continue

                    print(f"Sum: {recursive_sum(n)}")

                case "4":
                    n = int(input("Enter an integer: "))

                    print(f"Sum of digits: {sum_digits(n)}")

                case "5":
                    text = input("Enter a string: ")

                    print(f"Reversed: {reverse_string(text)}")

                case "6":
                    text = input("Enter a word: ").strip().lower()

                    if is_palindrome(text):
                        print("It is a palindrome.")
                    else:
                        print("It is not a palindrome.")

                case "7":
                    a = int(input("Enter first integer: "))
                    b = int(input("Enter second integer: "))

                    print(f"GCD: {gcd(a, b)}")

                case "8":
                    print("Recursion calculator closed.")
                    break

                case _:
                    print("Invalid option.")

        except ValueError:
            print("Please enter a valid integer.")

        except RecursionError:
            print("Input is too large for this recursive function.")


if __name__ == "__main__":
    main()