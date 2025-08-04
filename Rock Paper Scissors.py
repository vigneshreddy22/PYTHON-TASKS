import random

def get_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        return "You win!"
    else:
        return "Computer wins!"

def play_rps():
    choices = ["rock", "paper", "scissors"]

    print("🎮 Welcome to Rock-Paper-Scissors Game!")
    
    while True:
        user_choice = input("Enter rock, paper, or scissors (or 'exit' to quit): ").lower()

        if user_choice == "exit":
            print("Thanks for playing. Goodbye!")
            break
        elif user_choice not in choices:
            print("Invalid choice. Please choose rock, paper, or scissors.\n")
            continue

        computer_choice = random.choice(choices)
        print(f"🧑 You chose: {user_choice}")
        print(f"💻 Computer chose: {computer_choice}")

        result = get_winner(user_choice, computer_choice)
        print(f"🏆 Result: {result}\n")

# Run the game
play_rps()