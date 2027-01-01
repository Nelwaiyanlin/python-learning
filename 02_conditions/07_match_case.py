# Topic: Match Case
# Objective: Learn structural pattern matching in Python


# Example 1: Day of the week
day = input("Enter a day of the week: ").strip().lower()

match day:
    case "monday":
        print("Start of the week.")
    case "friday":
        print("Almost the weekend.")
    case "saturday" | "sunday":
        print("Enjoy your weekend!")
    case "tuesday" | "wednesday" | "thursday":
        print("Keep working hard!")
    case _:
        print("Invalid day.")


# Example 2: Traffic light
color = input("\nEnter a traffic light color: ").strip().lower()

match color:
    case "red":
        print("Stop.")
    case "yellow":
        print("Caution.")
    case "green":
        print("Go.")
    case _:
        print("Invalid color.")


# Example 3: Simple calculator
num1 = float(input("\nEnter the first number: "))
operator = input("Enter an operator (+, -, *, /): ").strip()
num2 = float(input("Enter the second number: "))

match operator:
    case "+":
        print(f"Result: {num1 + num2}")
    case "-":
        print(f"Result: {num1 - num2}")
    case "*":
        print(f"Result: {num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"Result: {num1 / num2}")
        else:
            print("Cannot divide by zero.")
    case _:
        print("Invalid operator.")


# Example 4: Restaurant menu
print("\n--- Restaurant Menu ---")
print("1. Ramen - 800 yen")
print("2. Curry - 700 yen")
print("3. Sushi - 1200 yen")
print("4. Coffee - 350 yen")

choice = input("Select a menu number: ").strip()

match choice:
    case "1":
        print("You ordered ramen.")
        print("Total: 800 yen")
    case "2":
        print("You ordered curry.")
        print("Total: 700 yen")
    case "3":
        print("You ordered sushi.")
        print("Total: 1200 yen")
    case "4":
        print("You ordered coffee.")
        print("Total: 350 yen")
    case _:
        print("Invalid menu selection.")


# Example 5: HTTP status codes
status_code = int(input("\nEnter an HTTP status code: "))

match status_code:
    case 200:
        print("OK")
    case 201:
        print("Created")
    case 400:
        print("Bad Request")
    case 401:
        print("Unauthorized")
    case 403:
        print("Forbidden")
    case 404:
        print("Not Found")
    case 500:
        print("Internal Server Error")
    case _:
        print("Status code not listed.")


# Example 6: Programming language
language = input("\nEnter a programming language: ").strip().lower()

match language:
    case "python":
        print("Automation, AI, and data science.")
    case "javascript":
        print("Web development.")
    case "java":
        print("Enterprise applications.")
    case "c" | "c++":
        print("System programming.")
    case "kotlin":
        print("Android development.")
    case _:
        print("Language not listed.")


# Example 7: Score evaluation with guards
score = int(input("\nEnter your exam score: "))

match score:
    case _ if score < 0 or score > 100:
        print("Invalid score.")
    case _ if score >= 90:
        print("Grade: A")
    case _ if score >= 80:
        print("Grade: B")
    case _ if score >= 70:
        print("Grade: C")
    case _ if score >= 60:
        print("Grade: D")
    case _:
        print("Grade: F")