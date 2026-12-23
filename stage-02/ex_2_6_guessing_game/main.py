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
from input_utils import read_number
from storage import load_history, save_match
from game import (
    MAX_ATTEMPTS,
    MAX_NUMBER,
    MIN_NUMBER,
    build_match_record,
    calculate_stats,
    evaluate_guess,
    is_game_over,
)

def run_game() -> None:
    history_file = Path(__file__).resolve().parent / "game_history.json"
    history_loaded, backup_path = load_history(history_file)

    if backup_path is not None:
        print(
            f"Warning: Corrupted history file backed up to '{backup_path.name}'. Starting fresh!\n"
        )

    total_games, wins, win_rate = calculate_stats(history_loaded)
    print(f"Games played: {total_games} | Wins: {wins} | Win rate: {win_rate:.1f}%\n")

    secret = randint(MIN_NUMBER, MAX_NUMBER)
    attempts_used = 0
    won = False

    while not is_game_over(attempts_used, won, MAX_ATTEMPTS):
        prompt = f"Attempt {attempts_used + 1}/{MAX_ATTEMPTS} - Guess the number ({MIN_NUMBER}-{MAX_NUMBER}): "
        user_num = read_number(prompt, MIN_NUMBER, MAX_NUMBER)

        if not user_num.is_integer():
            print("Only whole numbers are allowed!")
            continue

        attempts_used += 1
        result = evaluate_guess(secret, int(user_num))

        if result == "low":
            print("Your guess is smaller than the secret number!")
        elif result == "high":
            print("Your guess is bigger than the secret number!")
        else:
            won = True
            print(
                f"You won in {attempts_used} {'attempts' if attempts_used > 1 else 'attempt'}!"
            )

    if not won:
        print(f"You lost! The secret number was {secret}.")

    match_result = build_match_record(secret, attempts_used, won)
    save_match(history_file, history_loaded, match_result)


if __name__ == "__main__":
    try:
        run_game()
    except (KeyboardInterrupt, EOFError):
        print("\nGame interrupted. Goodbye!")
