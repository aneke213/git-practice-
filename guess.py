import random

secret = random.randint(1, 10)

level: select level (1-10)

print(secret)

guess = int(input("Pick a number (1-10): "))

while guess != secret:
    if guess > secret:
        print("Too high!")
    else:
        print("Too low!")

    guess = int(input("Guess again: "))

print("Congratulations! You guessed it!")
