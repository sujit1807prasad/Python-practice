import random


def play():
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} tries.\n")

    while attempts < max_attempts:
        guess_text = input(f"Guess #{attempts + 1}: ")

        # Type casting + input validation
        try:
            guess = int(guess_text)
        except ValueError:
            print("Please enter a whole number.\n")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!\n")
        elif guess > secret:
            print("Too high!\n")
        else:
            print(f"Correct! You got it in {attempts} tries.")
            return

    print(f"Out of tries. The number was {secret}.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
