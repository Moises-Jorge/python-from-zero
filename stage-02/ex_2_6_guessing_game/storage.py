import json
from pathlib import Path
from datetime import datetime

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
