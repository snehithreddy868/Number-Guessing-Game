import random

def play_game():
    print("Welcome to the Number Guessing Game!")
    print("Choose your difficulty level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")
    
    max_num = 100
    max_attempts = 7
    
    while True:
        level = input("Enter difficulty (1/2/3): ")
        if level == "1":
            max_num = 50
            max_attempts = 10
            break
        elif level == "2":
            max_num = 100
            max_attempts = 7
            break
        elif level == "3":
            max_num = 200
            max_attempts = 5
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    print(f"\nI have selected a random number between 1 and {max_num}.")
    print(f"You have {max_attempts} attempts to guess it.")

    # Computer generates a random number
    secret_number = random.randint(1, max_num)
    attempts = 0

    # Loop for user guesses
    while attempts < max_attempts:
        try:
            # User inputs their guess
            guess_str = input("\nEnter your guess: ")
            guess = int(guess_str)
            attempts += 1
            attempts_left = max_attempts - attempts

            # Show hints based on the guess
            if guess < secret_number:
                print(f"Too low! Attempts left: {attempts_left}")
            elif guess > secret_number:
                print(f"Too high! Attempts left: {attempts_left}")
            else:
                print(f"\nCongratulations! You guessed the number {secret_number} correctly in {attempts} attempts.")
                return
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            
    print(f"\nGame Over! You've run out of attempts. The number was {secret_number}.")

if __name__ == "__main__":
    play_game()
