logo = """
 _____________________
|  _________________  |
| | JO           0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
"""


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


arithmetic_dictionary = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculator():
    print(logo)
    num1 = float(input("What's your first number?\n"))
    should_accumulate = True

    while should_accumulate:
        for symbol in arithmetic_dictionary:
            print(symbol)

        operator = input("Pick an operator from the above:\n")

        if operator not in arithmetic_dictionary:
            print("That operator is not available. Please try again.")
            continue

        num2 = float(input("What's your second number?\n"))

        calculation_function = arithmetic_dictionary[operator]
        sol = calculation_function(num1, num2)

        print(f"The solution is {num1} {operator} {num2} = {sol}")

        choice = input(
            f"Type 'y' to continue calculating with {sol}, "
            "or 'n' to start a new calculation:\n"
        ).lower()

        if choice == "y":
            num1 = sol
        else:
            should_accumulate = False
            print("\n" * 20)


def main():
    while True:
        calculator()
