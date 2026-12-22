"""
Edge Case Handling & Design Decisions (Exercise 2.5):

1. Missing File (First Run):
   - Checked via `if not path.exists(): return []`.
   - Decision: On the first execution, no history exists yet. Returning an empty
     list allows the game to display 0 played games (0.0% win rate) and create
     the JSON file cleanly after the first match finishes.

2. Corrupted File (`json.JSONDecodeError`):
   - Caught specifically via `except json.JSONDecodeError:` when reading the file.
   - Decision: Deleting or overwriting a corrupted file silently destroys user
     data that might be manually recoverable. Instead, the corrupted file is
     renamed with a timestamp (`_corrupted_<timestamp>.json`) to preserve the
     original bytes for inspection, the user is warned, and a fresh empty
     history list is started so the current session is not blocked.
"""

import json
from pathlib import Path
from random import randint
from datetime import datetime
from ex_2_3 import read_number

def load_history(path: Path) -> list[dict]:
    """Loads game history from JSON, backing up the file if corrupted."""
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                raise json.JSONDecodeError("Expected a JSON list", "", 0)
            return data
    except json.JSONDecodeError:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = path.with_name(f"{path.stem}_corrupted_{timestamp}{path.suffix}")
        path.rename(backup_path)
        print(f"Warning: Corrupted history file backed up to '{backup_path.name}'. Starting fresh!")
        return []

def save_match(path: Path, history: list[dict], match_data: dict) -> None:
    """Appends a new match record and saves the updated history to JSON."""
    history.append(match_data)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)

def show_stats(history: list[dict]) -> None:
    total_games = len(history)
    wins = sum(1 for match in history if match.get("won") is True)
    win_rate = (wins / total_games) * 100 if total_games > 0 else 0.0
    print(f"Games played: {total_games} | Wins: {wins} | Win rate: {win_rate:.1f}%\n")

def play_game() -> dict:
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

    match_data = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "secret_number": pc_num,
        "attempts": attempts_used,
        "won": won
    }
    return match_data

if __name__ == "__main__":
    history_file = Path(__file__).parent / "game_history.json"

    history_loaded = load_history(history_file)
    show_stats(history_loaded)

    match_result = play_game()
    save_match(history_file, history_loaded, match_result)
