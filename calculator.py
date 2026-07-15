"""
CodSoft Python Programming Internship - Task 2
Simple Calculator
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "1": ("Addition (+)", add),
    "2": ("Subtraction (-)", subtract),
    "3": ("Multiplication (*)", multiply),
    "4": ("Division (/)", divide),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_operation_choice():
    print("\nSelect an operation:")
    for key, (label, _) in OPERATIONS.items():
        print(f"  {key}. {label}")
    while True:
        choice = input("Enter choice (1-4): ").strip()
        if choice in OPERATIONS:
            return choice
        print("Invalid choice. Please enter 1, 2, 3, or 4.")


def main():
    print("=" * 40)
    print("        SIMPLE PYTHON CALCULATOR")
    print("=" * 40)

    while True:
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        choice = get_operation_choice()

        label, operation = OPERATIONS[choice]
        try:
            result = operation(num1, num2)
            symbol = label.split("(")[-1].strip(")")
            print(f"\nResult: {num1} {symbol} {num2} = {result}")
        except ZeroDivisionError as e:
            print(f"\nError: {e}")

        again = input("\nPerform another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()