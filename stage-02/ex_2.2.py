"""
Theoretical Answer:
`float("nan") < 0 or float("nan") > 20` evaluates to `False` because `nan` (Not a Number)
represents an undefined numeric value. By IEEE 754 definition, any ordered comparison
(`<`, `>`, `<=`, `>=`, `==`) involving `nan` always returns `False`.

My previous code in 1.4 accepted `nan` because all `if` and `elif` comparisons
evaluated to `False`, so execution fell through to the default `else` branch and
printed "Excellent".
"""

import math


def safe_read_float(
    prompt: str, minimum: float | None = None, maximum: float | None = None
) -> float:
    """Safely reads a finite float within optional bounds from user input."""
    while True:
        entry_value = input(prompt).strip()
        try:
            value = float(entry_value)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if not math.isfinite(value):
            print("Undefined (NaN) or infinite values are not allowed.")
            continue

        if minimum is not None and value < minimum:
            print(f"Value cannot be less than {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"Value cannot be greater than {maximum}.")
            continue

        return value


def classify_rating(rating: float) -> str:
    """Classifies a rating between 0 and 20, raising ValueError for invalid inputs."""
    if not math.isfinite(rating):
        raise ValueError("Rating must be a finite number.")
    if rating < 0 or rating > 20:
        raise ValueError("Rating must be between 0 and 20.")

    if rating < 10:
        return "Failed"
    elif rating < 14:
        return "Approved"
    elif rating < 17:
        return "Good"
    else:
        return "Excellent"


if __name__ == "__main__":
    user_rating = safe_read_float("Enter your rating (0-20): ", minimum=0, maximum=20)
    classification = classify_rating(user_rating)
    print(classification)

    try:
        print(f"\nPC rating:\n{classify_rating(-5)}")
    except ValueError as err:
        print(err)
