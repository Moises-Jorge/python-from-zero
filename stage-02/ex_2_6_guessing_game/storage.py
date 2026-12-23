"""
History Storage & Corruption Handling (R1):

1. Exception Choice — `(json.JSONDecodeError, UnicodeDecodeError)` vs `ValueError`:
   Both `json.JSONDecodeError` and `UnicodeDecodeError` inherit from `ValueError`.
   I chose to catch the explicit tuple `(json.JSONDecodeError, UnicodeDecodeError)`
   rather than the broader `ValueError` parent class.
   - Trade-off: Catching `ValueError` is shorter, but it risks silently masking
     unrelated bugs (such as an invalid value passed to a helper inside `try`).
     Catching the two specific subclasses handles both malformed JSON syntax and
     invalid UTF-8 byte sequences while letting unexpected `ValueError` bugs surface.

2. Content Validation (`is_valid_history`):
   Valid JSON syntax does not guarantee the expected schema (e.g. `[1, 2, 3]` or
   `[{"won": true}, "x"]`). Validating the schema explicitly avoids using
   `raise json.JSONDecodeError(...)` as control flow and prevents downstream
   `AttributeError` crashes in `calculate_stats`.

3. Unique Backup Naming:
   Includes microseconds (`%f`) and an incremental suffix fallback (`_1`, `_2`, ...)
   so two crashes within the same second never overwrite a previous backup on Linux
   or raise `FileExistsError` on Windows.

8-Case Validation Table:

| File Content               | Expected Result                     | Actual Result                       |
|----------------------------|-------------------------------------|-------------------------------------|
| Missing file               | Returns `([], None)`                | Returns `([], None)`                |
| Empty file (`""`)          | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
| `{bad` (syntax error)      | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
| `{"a": 1}` (not a list)    | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
| `[]` (empty valid list)    | Returns `([], None)`                | Returns `([], None)`                |
| `[1, 2, 3]` (wrong items)  | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
| `[{"won": true}, "x"]`     | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
| Invalid UTF-8 bytes        | Backs up file, returns `([], path)` | Backs up file, returns `([], path)` |
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Any


def is_valid_history(data: Any) -> bool:
    """Checks that data is a list of dicts with boolean 'won' and integer 'attempts'."""
    if not isinstance(data, list):
        return False

    for item in data:
        if not isinstance(item, dict):
            return False
        if "won" not in item or "attempts" not in item:
            return False
        if not isinstance(item["won"], bool):
            return False
        # In Python, bool is a subclass of int, so we explicitly exclude bool
        if not isinstance(item["attempts"], int) or isinstance(item["attempts"], bool):
            return False

    return True


def _create_unique_backup_path(path: Path) -> Path:
    """Generates a guaranteed unique backup path even within the same second."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    candidate = path.with_name(f"{path.stem}_corrupted_{timestamp}{path.suffix}")
    counter = 1
    while candidate.exists():
        candidate = path.with_name(
            f"{path.stem}_corrupted_{timestamp}_{counter}{path.suffix}"
        )
        counter += 1
    return candidate


def load_history(path: Path) -> tuple[list[dict], Path | None]:
    """Loads game history from JSON. Moves invalid/corrupted files to a unique backup."""
    if not path.exists():
        return [], None

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError):
        backup_path = _create_unique_backup_path(path)
        path.rename(backup_path)
        return [], backup_path

    if not is_valid_history(data):
        backup_path = _create_unique_backup_path(path)
        path.rename(backup_path)
        return [], backup_path

    return data, None


def save_match(path: Path, history: list[dict], match_data: dict) -> None:
    """Appends a new match record and saves the updated history to JSON."""
    history.append(match_data)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)
