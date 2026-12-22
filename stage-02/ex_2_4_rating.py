"""
Robustness Test Log (Exercise 2.4 - Rating Classifier)

| Test Input | Program Behavior                                              | Crashed? |
|------------|---------------------------------------------------------------|----------|
| "abc"      | Prints "Invalid input. Please enter a valid number." & loops  | No       |
| "" (empty) | Prints "Invalid input. Please enter a valid number." & loops  | No       |
| "-5"       | Prints "Number must be between 0 and 20." & loops             | No       |
| "nan"      | Prints "Undefined (NaN) or infinite values are not allowed."  | No       |
"""

from ex_2_2 import classify_rating
from ex_2_3 import read_number

if __name__ == "__main__":
    try:
        rating = read_number("enter your rating [0-20]: ", 0, 20)
        classification = classify_rating(rating)
    except ValueError as err:
        print(err)
    else:
        print(classification)
    finally:
        print("Program ended!")
