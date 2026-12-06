# Task 5: Number Guessing Game
import random

secret = random.randint(1, 100)
MAX_ATTEMPTS = 7
attempts = 0
won = False

while attempts < MAX_ATTEMPTS:
    try:
        guess = int(input("Guess the number (1-100): "))
    except ValueError:
        print("Invalid input. Enter a whole number.")
        continue
    if guess < 1 or guess > 100:
        print("Guess must be between 1 and 100 (not counted).")
        continue

    attempts += 1
    if guess == secret:
        won = True
        if attempts == 1:
            print("Perfect score! You guessed it on the first attempt!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
        break
    elif guess < secret:
        print("Too low. The secret number is higher.")
    else:
        print("Too high. The secret number is lower.")

if not won:
    print(f"Out of attempts. The secret number was {secret}.")
