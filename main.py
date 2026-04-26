from services.game_service import play_sps
from utils.helper import get_user_choice

def game_menu():
    while True:
        print("\n====== GAME MENU ======")
        print("1. Play Stone-Paper-Scissors")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            user = get_user_choice()
            result, computer = play_sps(user)

            print("Computer chose:", computer)
            print("Result:", result)

        elif choice == "2":
            print("Thanks for playing!")
            break

        else:
            print("Invalid choice. Try again.")


# Start program
game_menu()