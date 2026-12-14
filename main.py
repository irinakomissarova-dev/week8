import random

number = random.randint(1, 10)
attempts = 3

while attempts > 0:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts -= 1
    if guess == number:
        print("Congratulations! You have guessed the number!")
        break
    print(f"Attempts left: {attempts}")
else:
    print(f"Game over! The secret number was: {number}")
