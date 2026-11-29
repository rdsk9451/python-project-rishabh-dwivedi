import random

# Tuple of valid choices (immutable sequence)
VALID_CHOICES = ("rock", "paper", "scissors")

# Tuple of tuples defining winning combinations: (winner, loser)
WINNING_RULES = (
    ("rock", "scissors"),
    ("paper", "rock"),
    ("scissors", "paper"),
)


def get_total_rounds():
    """Prompts the user for an odd number of rounds for a Best-of-N match."""
    while True:
        user_input = input("Enter an odd number of rounds (e.g., 3, 5, 7): ").strip()
        if user_input.isdigit():
            rounds = int(user_input)
            if rounds > 0 and rounds % 2 == 1:
                return rounds
        print("Invalid input. Please enter a positive odd number.\n")


def get_user_choice():
    """Gets and validates the player's move using string methods."""
    while True:
        choice = input("Choose Rock, Paper, or Scissors (or 'quit' to exit): ").strip().lower()
        if choice in VALID_CHOICES or choice == "quit":
            return choice
        print("Invalid choice! Try again.\n")


def get_computer_choice():
    """Randomly selects a move for the computer from the valid choices tuple."""
    return random.choice(VALID_CHOICES)


def determine_round_winner(user_move, comp_move):
    """Compares moves against WINNING_RULES and returns the round outcome."""
    if user_move == comp_move:
        return "tie"
    elif (user_move, comp_move) in WINNING_RULES:
        return "user"
    else:
        return "computer"


def display_scoreboard(user_score, comp_score, ties, round_num, total_rounds):
    """Displays the formatted live scoreboard."""
    print("\n" + "=" * 35)
    print(f" SCOREBOARD (Round {round_num}/{total_rounds})")
    print("=" * 35)
    print(f" You: {user_score}  |  Computer: {comp_score}  |  Ties: {ties}")
    print("=" * 35 + "\n")


def display_match_summary(user_score, comp_score, match_history):
    """Prints the final match result and a round-by-round history list."""
    print("\n" + "*" * 40)
    print("             FINAL RESULT")
    print("*" * 40)

    if user_score > comp_score:
        print(f"Congratulations! You won the series {user_score}-{comp_score}!")
    elif comp_score > user_score:
        print(f"Computer won the series {comp_score}-{user_score}. Better luck next time!")
    else:
        print(f"The series ended in a draw ({user_score}-{comp_score}).")

    print("\nMatch History:")
    for entry in match_history:
        print(f" - {entry}")
    print("*" * 40)


def play_game():
    """Main function controlling the Best-of-N game loop."""
    print("Welcome to Rock-Paper-Scissors (Best-of-N)!\n")
    total_rounds = get_total_rounds()
    majority_needed = (total_rounds // 2) + 1

    user_score = 0
    comp_score = 0
    ties = 0
    current_round = 1
    match_history = []  # List to store round summaries

    while current_round <= total_rounds:
        # Stop early if someone has already clinched the Best-of-N series
        if user_score == majority_needed or comp_score == majority_needed:
            print(f"\nSeries clinched! Someone reached {majority_needed} wins.")
            break

        print(f"--- Round {current_round} of {total_rounds} ---")
        user_move = get_user_choice()

        if user_move == "quit":
            print("\nGame exited early by player.")
            break

        comp_move = get_computer_choice()
        print(f"You chose: {user_move.capitalize()} | Computer chose: {comp_move.capitalize()}")

        winner = determine_round_winner(user_move, comp_move)

        if winner == "user":
            user_score += 1
            result_text = "You won!"
        elif winner == "computer":
            comp_score += 1
            result_text = "Computer won!"
        else:
            ties += 1
            result_text = "It's a tie!"

        print(f"Result: {result_text}")

        # Record round details in the history list
        summary = f"Round {current_round}: You ({user_move}) vs Comp ({comp_move}) -> {result_text}"
        match_history.append(summary)

        display_scoreboard(user_score, comp_score, ties, current_round, total_rounds)
        current_round += 1

    display_match_summary(user_score, comp_score, match_history)


if __name__ == "__main__":
    play_game()