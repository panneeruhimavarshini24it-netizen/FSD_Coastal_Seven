
import random

print("===== NUMBER GUESSING GAME =====")

while True:

    target = random.randint(1, 100)
    attempts = 0

    print("\nI selected a number between 1 and 100!")

    while True:

        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess == target:
            print("Congratulations! You won!")
            print(f"Attempts taken: {attempts}")
            break

        elif guess > target:
            print("Too High!")

        else:
            print("Too Low!")

        difference = abs(target - guess)

        if difference <= 5:
            print("HOT! You are very close!")
        else:
            print("COLD! You are far away!")

    replay = input("\nDo you want to play again? (yes/no): ")

    if replay.lower() != "yes":
        print("Thank you for playing!")
        break

print("Game Over!")
