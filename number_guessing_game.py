
import random

print("================================")
print("      NUMBER GUESSING GAME")
print("================================")

while True:

    print("\nSelect Difficulty Level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Difficult")

    choice = input("\nEnter your choice (1/2/3): ")

    # Set difficulty level
    if choice == "1":
        max_number = 50
        max_attempts = 10
        level = "Easy"

    elif choice == "2":
        max_number = 100
        max_attempts = 7
        level = "Medium"

    elif choice == "3":
        max_number = 200
        max_attempts = 5
        level = "Difficult"

    else:
        print("Invalid choice! Please select again.")
        continue

    secret_number = random.randint(1, max_number)
    attempts = 0

    print("\nYou selected:", level)
    print("Guess a number between 1 and", max_number)
    print("You have", max_attempts, "attempts.")

    # Guessing loop
    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > max_number:
                print("Please enter a number within the range!")
                continue

        except ValueError:
            print("Invalid input! Enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too Low! Try a higher number.")

        elif guess > secret_number:
            print("Too High! Try a lower number.")

        else:
            print("\nCongratulations! You Won!")
            print("Secret Number:", secret_number)
            print("Difficulty:", level)
            print("Total Attempts:", attempts)
            break

        print("Attempts remaining:", max_attempts - attempts)

    else:
        print("\nGame Over! You lost.")
        print("The correct number was:", secret_number)

    # Play again
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("\nThank you for playing!")
        print("Game Finished!")
        break

