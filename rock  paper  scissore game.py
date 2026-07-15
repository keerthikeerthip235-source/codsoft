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