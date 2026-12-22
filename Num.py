import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")

while True:
    try:
        guess = int(input("Guess a number (1-100): "))
        attempts += 1

        if guess == number:
            print("Congratulations! Correct Guess!")
            print("Attempts:", attempts)
            break

        elif guess < number:
            print("Too Low! Try Again.")

        else:
            print("Too High! Try Again.")

    except ValueError:
        print("Please enter a valid number!")