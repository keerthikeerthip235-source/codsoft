tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1.Add Task")
    print("2.View Tasks")
    print("3.Delete Task")
    print("4.exit")
    choice = input("Enter your choice:")

    if choice == "1":
        task = input("Enter the task:")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(tasks, 1):
                print(i, ".", task)

    elif choice == "3":
        if not tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(tasks, 1):
                print(i, ".", task)
            num = input("Enter task number to delete:")
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                removed = tasks.pop(int(num) - 1)
                print(removed, "deleted successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Exiting... Bye!")
        break

    else:
        print("Invalid choice, try again.")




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




import random
import string

def generate_password(length=12, use_upper=True, use_lower=True, 
                        use_digits=True, use_symbols=True):
    



    """Generate a random password based on selected character types."""
    
    if length < 4:
        raise ValueError("Password length should be at least 4 for security.")
    
    character_pool = ""
    guaranteed_chars = []

    if use_upper:
        character_pool += string.ascii_uppercase
        guaranteed_chars.append(random.choice(string.ascii_uppercase))
    if use_lower:
        character_pool += string.ascii_lowercase
        guaranteed_chars.append(random.choice(string.ascii_lowercase))
    if use_digits:
        character_pool += string.digits
        guaranteed_chars.append(random.choice(string.digits))
    if use_symbols:
        character_pool += string.punctuation
        guaranteed_chars.append(random.choice(string.punctuation))

    if not character_pool:
        raise ValueError("At least one character type must be selected.")

    # Fill the rest of the password length randomly
    remaining_length = length - len(guaranteed_chars)
    password_chars = guaranteed_chars + [
        random.choice(character_pool) for _ in range(remaining_length)
    ]

    # Shuffle so guaranteed characters aren't always at the start
    random.shuffle(password_chars)

    return ''.join(password_chars)


def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Password length (min 4): "))
        use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
        use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
        use_digits = input("Include digits? (y/n): ").lower() == 'y'
        use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
        print(f"\nGenerated password: {password}")

    except ValueError as e:
        print(f"Error: {e}")
if __name__ == "__main__":
    main()




    contacts = {}

while True:
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email: ")

        contacts[name] = {"Phone": phone, "Email": email}
        print("Contact added successfully!")

    elif choice == "2":
        if contacts:
            for name, details in contacts.items():
                print(f"\nName: {name}")
                print(f"Phone: {details['Phone']}")
                print(f"Email: {details['Email']}")
        else:
            print("No contacts found.")

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print("Name:", name)
            print("Phone:", contacts[name]["Phone"])
            print("Email:", contacts[name]["Email"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to update: ")
        if name in contacts:
            contacts[name]["Phone"] = input("Enter new Phone: ")
            contacts[name]["Email"] = input("Enter new Email: ")
            print("Contact updated successfully!")
        else:
            print("Contact not found.")

    elif choice == "5":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")

    elif choice == "6":
        print("Thank you! Exiting Contact Book.")
        break

    else:
        print("Invalid choice. Please try again.")

        """
=========================================
CodSoft Python Programming Internship
Task 5 - Rock Paper Scissors Game
Developed by: Keerthi
Language: Python
=========================================
"""

import random

# -----------------------------
# Function to display title
# -----------------------------
def display_title():
    print("=" * 50)
    print("      ROCK PAPER SCISSORS GAME")
    print("=" * 50)

# -----------------------------
# Function to display rules
# -----------------------------
def show_rules():
    print("\nGAME RULES")
    print("- Rock beats Scissors")
    print("- Scissors beats Paper")
    print("- Paper beats Rock")
    print("- Enter rock, paper or scissors")
    print("- Type 'exit' anytime to quit\n")

# -----------------------------
# Function to get user choice
# -----------------------------
def get_user_choice():
    while True:
        choice = input("Enter your choice: ").lower()

        if choice == "exit":
            return "exit"

        if choice in ["rock", "paper", "scissors"]:
            return choice

        print("Invalid choice! Try again.\n")

# -----------------------------
# Function for computer choice
# -----------------------------
def get_computer_choice():
    options = ["rock", "paper", "scissors"]
    return random.choice(options)

# -----------------------------
# Function to decide winner
# -----------------------------
def check_winner(user, computer):

    if user == computer:
        return "Tie"

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "User"

    else:
        return "Computer"

# -----------------------------
# Function to display score
# -----------------------------
def display_score(user_score, computer_score, tie_score):
    print("\nCurrent Score")
    print("-" * 25)
    print("You       :", user_score)
    print("Computer  :", computer_score)
    print("Tie       :", tie_score)
    print("-" * 25)

# -----------------------------
# Main Program
# -----------------------------
display_title()
show_rules()

user_score = 0
computer_score = 0
tie_score = 0
round_number = 1

while True:

    print("\n========== ROUND", round_number, "==========")

    user_choice = get_user_choice()

    if user_choice == "exit":
        break

    computer_choice = get_computer_choice()

    print("\nYour Choice      :", user_choice)
    print("Computer Choice  :", computer_choice)

    result = check_winner(user_choice, computer_choice)

    if result == "User":
        print("You Win This Round!")
        user_score += 1

    elif result == "Computer":
        print("Computer Wins This Round!")
        computer_score += 1

    else:
        print("Round Tied!")
        tie_score += 1

    display_score(user_score, computer_score, tie_score)

    again = input("\nPlay another round? (yes/no): ").lower()

    if again != "yes":
        break

    round_number += 1

# -----------------------------
# Final Result
# -----------------------------
print("\n")
print("=" * 50)
print("FINAL GAME SUMMARY")
print("=" * 50)

print("Total User Score     :", user_score)
print("Total Computer Score :", computer_score)
print("Total Tie            :", tie_score)

if user_score > computer_score:
    print("\nCongratulations! Overall Winner: YOU")

elif computer_score > user_score:
    print("\nOverall Winner: COMPUTER")

else:
    print("\nOverall Result: DRAW")

print("\nThank You For Playing!")
print("=" * 50)