from datetime import datetime

MIN_NUMBER = 1
MAX_NUMBER = 20
MAX_ATTEMPTS = 5


def evaluate_guess(secret: int, guess: int) -> str:
    """Evaluates a guess against the secret number without any I/O."""
    if guess < MIN_NUMBER or guess > MAX_NUMBER:
        raise ValueError(f"Guess must be between {MIN_NUMBER} and {MAX_NUMBER}.")
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"


def is_game_over(attempts_used: int, won: bool, max_attempts: int = MAX_ATTEMPTS) -> bool:
    """Determines whether the match has ended due to winning or exhausting attempts."""
    return won or attempts_used >= max_attempts


def calculate_stats(history: list[dict]) -> tuple[int, int, float]:
    """Calculates total games, wins, and win rate percentage."""
    total_games = len(history)
    wins = sum(1 for match in history if match.get("won") is True)
    win_rate = (wins / total_games) * 100 if total_games > 0 else 0.0

    return total_games, wins, win_rate


def build_match_record(secret: int, attempts: int, won: bool) -> dict:
    """Builds a structured dictionary representing a finished match."""
    return {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "secret_number": secret,
        "attempts": attempts,
        "won": won,
    }
