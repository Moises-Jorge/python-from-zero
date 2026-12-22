"""
Import Side-Effects Prediction & Test (Exercise 2.6):

Prediction:
When Python imports a module, it executes all top-level statements from top to bottom.
If an imported module contains a bare `input()` call at the top level (outside any
function or `if __name__ == "__main__":` guard), the program will immediately pause
and prompt the user for input during the `import` statement itself—before `main.py`
even starts running its own code.

Test Result:
Confirmed. Importing a test module with a top-level `input("Enter name: ")` blocked
execution immediately on the `import` line and waited for user input. Placing all
terminal execution behind `if __name__ == "__main__":` in `main.py` prevents this
side effect when modules are imported.
"""

import sys
from pathlib import Path
from random import randint
# Allows importing ex_2_3 from the folder above (stage-02)
sys.path.append(str(Path(__file__).resolve().parent.parent))
from game import calculate_stats, build_match_record
from storage import load_history, save_match
from ex_2_3 import read_number

def run_game() -> None:
    history_file = Path(__file__).resolve().parent / "game_history.json"
    history_loaded = load_history(history_file)

    total_games, wins, win_rate = calculate_stats(history_loaded)
    print(f"Games played: {total_games} | Wins: {wins} | Win rate: {win_rate:.1f}%\n")

    # Game data
    pc_num = randint(1, 20)
    counter = 1
    won = False
    attempts_used = 5

    while counter <= 5:
        user_num = read_number(f"Attempt {counter}/5 - Guess the number (1-20): ", 1, 20)
        if not user_num.is_integer():
            print("Only whole numbers are allowed!")
            continue

        if user_num < pc_num:
            print("Your guess is smaller than the secret number!")
        elif user_num > pc_num:
            print("Your guess is bigger than the secret number!")
        else:
            print(f"You won in {counter} {'attempts' if counter > 1 else 'attempt'}!")
            won = True
            attempts_used = counter
            break
        counter += 1

    if not won:
        print(f"You lost! The secret number was {pc_num}.")

    match_result = build_match_record(pc_num, attempts_used, won)
    save_match(history_file, history_loaded, match_result)

if __name__ == "__main__":
    run_game()
