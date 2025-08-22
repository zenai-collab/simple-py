"""
Rock, Paper, Scissors Game
-------------------------
This script implements a simple command-line Rock, Paper, Scissors game.

Features:
- User plays against the computer.
- Input is validated and case-insensitive.
- Scores are tracked and displayed after each round.
- The user can play multiple rounds until they choose to quit.

How to run:
    python game.py

Author: (your name)
Date: August 2025
"""

def play_game():
    """
    Main function to play Rock, Paper, Scissors.
    Handles user input, computer choice, score tracking, and replay logic.
    """
    print("Welcome to Rock, Paper, Scissors!")
    options = ["rock", "paper", "scissors"]  # Valid choices
    user_score = 0  # Tracks user's score
    computer_score = 0  # Tracks computer's score
    round_num = 1  # Round counter
    while True:
        print(f"\nRound {round_num}")
        # Get and validate user input
        user_choice = input("Enter your choice (rock, paper, scissors): ").strip().lower()
        while user_choice not in options:
            print("Invalid choice. Please try again.")
            user_choice = input("Enter your choice (rock, paper, scissors): ").strip().lower()
        # Computer randomly selects a choice
        computer_choice = random.choice(options)
        print(f"Computer chose: {computer_choice}")
        # Determine the winner
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1
        print(f"Score: You {user_score} - Computer {computer_score}")
        # Ask if the user wants to play again
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            break
        round_num += 1
    # Print final results
    print(f"\nFinal Score: You {user_score} - Computer {computer_score}")
    print("Goodbye!")


import random

if __name__ == "__main__":
    play_game()

