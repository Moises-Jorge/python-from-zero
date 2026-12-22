"""
Robustness Test Log (Exercise 2.4 - Guess the Number)

| Test Input | Program Behavior                                              | Crashed? |
|------------|---------------------------------------------------------------|----------|
| "abc"      | Prints "Invalid input. Please enter a valid number." & loops  | No       |
| "" (empty) | Prints "Invalid input. Please enter a valid number." & loops  | No       |
| "-5"       | Prints "Number must be between 1 and 20." & loops             | No       |
| "nan"      | Prints "Undefined (NaN) or infinite values are not allowed."  | No       |
| "7.5"      | Prints "Only whole numbers are allowed!" without losing turn  | No       |
"""

from ex_2_3 import read_number
from random import randint

if __name__ == "__main__":
    pc_num = randint(1, 20)
    counter = 1

    while counter <= 5:
        try:
            user_num = read_number(f'Attempt {counter}/5 - Guess the number (1-20): ', 1, 20)
        except ValueError as err:
            print(err)
            break

        if not user_num.is_integer():
            print("Only whole numbers are allowed!")
            continue

        if user_num < pc_num:
            print('Your guess is smaller than the secret number!')
        elif user_num > pc_num:
            print('Your guess is bigger than the secret number!')
        else:
            print(f"You won in {counter} {'attempts' if counter > 1 else 'attempt'}!")
            break
        counter += 1
    if counter > 5:
        print(f'You lost. The number the computer chose was: {pc_num}!')
