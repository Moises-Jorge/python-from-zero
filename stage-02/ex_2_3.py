import math

def read_number(prompt: str, minimum: float, maximum: float) -> float:
    """Reads a float within [minimum, maximum] until valid input is given."""
    if minimum > maximum:
        raise ValueError("Minimum bound cannot be greater than maximum bound.")

    while True:
        entry = input(prompt)
        try:
            value = float(entry)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if not math.isfinite(value):
            print("Undefined (NaN) or infinite values are not allowed.")
            continue

        if value < minimum or value > maximum:
            print(f"Number must be between {minimum} and {maximum}.")
            continue

        return value

if __name__ == "__main__":
    try:
        num = read_number("enter a float number (0-25): ", 0, 25)
    except ValueError as err:
        print(err)
    else:
        print(f"The number entered is {num}!")
