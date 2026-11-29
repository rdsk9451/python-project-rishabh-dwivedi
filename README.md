# Rock-Paper-Scissors (Best-of-N)

A command-line Rock-Paper-Scissors game built in Python where you play a Best-of-N series against the computer with a live scoreboard and match history.

## Features
- **Best-of-N Format:** Prompts for an odd number of rounds and automatically ends the series early once a player clinches the majority of wins.
- **Input Validation:** Handles invalid inputs and extra spaces cleanly using string methods (`.strip()` and `.lower()`).
- **Modular Structure:** Organized into dedicated functions using tuples for fixed game rules and lists for tracking round-by-round match history.
- **Live Scoreboard:** Displays running scores for the player, computer, and ties after every round.

## How to Run
1. Ensure Python 3 is installed on your system.
2. Clone this repository or download `probyrd.py`.
3. Open your terminal in the project folder and run:
   ```bash
   python probyrd.py


   Welcome to Rock-Paper-Scissors (Best-of-N)!

Enter an odd number of rounds (e.g., 3, 5, 7): 3
--- Round 1 of 3 ---
Choose Rock, Paper, or Scissors (or 'quit' to exit): rock
You chose: Rock | Computer chose: Scissors
Result: You won!

===================================
 SCOREBOARD (Round 1/3)
===================================
 You: 1  |  Computer: 0  |  Ties: 0
===================================

--- Round 2 of 3 ---
Choose Rock, Paper, or Scissors (or 'quit' to exit): paper
You chose: Paper | Computer chose: Rock
Result: You won!

===================================
 SCOREBOARD (Round 2/3)
===================================
 You: 2  |  Computer: 0  |  Ties: 0
===================================


Series clinched! Someone reached 2 wins.

****************************************
             FINAL RESULT
****************************************
Congratulations! You won the series 2-0!

Match History:
 - Round 1: You (rock) vs Comp (scissors) -> You won!
 - Round 2: You (paper) vs Comp (rock) -> You won!
****************************************
