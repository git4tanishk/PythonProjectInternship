import random

words=('apple','banana','kiwi','mango')
hangman_art={0:("     ",
                "     ",
                "     "),
            1:( "   O   ",
                "       ",
                "       "),
            2:( "   O   ",
                "   |   ",
                "       "),
            3:( "   O   ",
                "  /|   ",
                "       "),
            4:( "   O   ",
                "  /|\\ ",
                "       "),
            5:( "   O   ",
                "  /|\\ ",
                "  /    "),
            6:( "   O   ",
                "  /|\\ ",
                "  / \\ ")}

def print_hangman(wrong_guesses):
    print('-'*30)
    for line in hangman_art[wrong_guesses]:
        print(line)
    print('-'*30)

def print_hint(hint):
    print(" ".join(hint))

def disp_answer(answer):
    pass

def main():
    answer=random.choice(words)
    hint=["_"]*len(answer) 
    wrong_guesses=0
    is_running=True
    guessed_letters=set()
    while is_running:
        print_hangman(wrong_guesses)
        print_hint(hint)

        # Win condition check
        if "_" not in hint:
            print(f"Congratulations! You guessed the word: {answer}")
            break
            
        # Lose condition check
        if wrong_guesses >= 6:
            print(f"You lost! The word was: {answer}")
            break

        guess=input("Enter a letter : ").lower() 

        if len(guess)!=1 or not guess.isalpha():
            print("INVALID!! guess")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed ")
            continue
        guessed_letters.add(guess)
        
        if guess in answer:
            for i in range(len(answer)):
                if answer[i]==guess:
                    hint[i]=guess
        else:
            wrong_guesses+=1
            print(f"Wrong guess! You have {6 - wrong_guesses} attempts left.")

if __name__ =="__main__":
    main()