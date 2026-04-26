import random

choices = ["stone", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)


def play_sps(user_choice):
    computer = get_computer_choice()

    if user_choice not in choices:
        return "Invalid choice!", computer

    if user_choice == computer:
        return "Draw!", computer

    if (user_choice == "stone" and computer == "scissors") or \
       (user_choice == "paper" and computer == "stone") or \
       (user_choice == "scissors" and computer == "paper"):
        return "You Win!", computer

    return "You Lose!", computer