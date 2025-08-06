import random

def play_game():
    options = ('rock', 'paper', 'scissors')
    computer = random.choice(options)
    
    player = None
    while player not in options:
        player = input("\nEnter your choice (rock, paper, scissors): ").lower()
        if player not in options:
            print("Invalid choice. Please try again.")
    
    print(f"\nPlayer: {player}")
    print(f"Computer: {computer}")
    
    if player == computer:
        print("It's a tie!")
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):
        print("You win!")
    else:
        print("You lose!")

def main():
    print("Welcome to Rock-Paper-Scissors!")
    print("-----------------------------")
    
    while True:
        play_game()
        
        while True:
            play_again = input("\nPlay again? (y/n): ").lower()
            if play_again in ('y', 'n'):
                break
            print("Please enter 'y' or 'n'.")
        
        if play_again == 'n':
            print("\nThanks for playing! Goodbye!")
            break

if __name__ == '__main__':
    main()