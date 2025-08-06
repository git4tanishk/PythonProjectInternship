import random

words = ('apple', 'banana', 'kiwi', 'mango', 'strawberry', 'pineapple')
hangman_art = {
    0: ("     ", "     ", "     "),
    1: ("   O   ", "       ", "       "),
    2: ("   O   ", "   |   ", "       "),
    3: ("   O   ", "  /|   ", "       "),
    4: ("   O   ", "  /|\\ ", "       "),
    5: ("   O   ", "  /|\\ ", "  /    "),
    6: ("   O   ", "  /|\\ ", "  / \\ ")
}

def print_hangman(wrong_guesses):
    print('-'*30)
    for line in hangman_art[wrong_guesses]:
        print(line)
    print('-'*30)

def print_hint(hint):
    print("Word:", " ".join(hint))

def main():
    while True:  # Game loop for multiple plays
        answer = random.choice(words)
        hint = ["_"] * len(answer)
        wrong_guesses = 0
        guessed_letters = set()

        while True:  # Round loop
            print_hangman(wrong_guesses)
            print_hint(hint)
            print("Guessed letters:", ", ".join(sorted(guessed_letters)))

            # Win condition
            if "_" not in hint:
                print(f"\nCongratulations! You guessed the word: {answer}")
                break

            # Lose condition
            if wrong_guesses >= 6:
                print(f"\nYou lost! The word was: {answer}")
                break

            guess = input("\nEnter a letter: ").lower().strip()

            # Input validation
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue

            if guess in guessed_letters:
                print(f"You've already guessed '{guess}'")
                continue

            guessed_letters.add(guess)

            if guess in answer:
                # Update hint for all occurrences of the letter
                for i, letter in enumerate(answer):
                    if letter == guess:
                        hint[i] = guess
                print(f"Good guess! '{guess}' is in the word.")
            else:
                wrong_guesses += 1
                print(f"Sorry, '{guess}' is not in the word. You have {6 - wrong_guesses} attempts left.")

        # Play again prompt
        play_again = input("\nWould you like to play again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()