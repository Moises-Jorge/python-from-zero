from datetime import datetime

def calculate_stats(history: list[dict]) -> tuple[int, int, float]:
    total_games = len(history)
    wins = sum(1 for match in history if match.get("won") is True)
    win_rate = (wins / total_games) * 100 if total_games > 0 else 0.0

    return total_games, wins, win_rate

def build_match_record(secret: int, attempts: int, won: bool) -> dict:
    return {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "secret_number": secret,
        "attempts": attempts,
        "won": won
    }
