import sys
import random

def guess_number(name="Guest Player"):
    game_count = 0
    player_wins = 0

    print(f"\n{name}, Let's play guess my number")

    def play_guess():
        nonlocal game_count
        nonlocal name
        nonlocal player_wins

        player_choice = input("\nGuess which number I'm thinking of . . . 1, 2, or 3\n\n")
        if player_choice not in ['1', '2', '3']:
            print (f"\n\n{name}, please choose a number betweem 1, 2, and 3")
            return play_guess()
        
        computer_choice = random.choice("123")

        print(f"\n{name}, you chose {player_choice}.")
        print(f"I was thinking about the number {computer_choice}")

        player = int(player_choice)
        computer = int(computer_choice)
        def decideWinner(player, computer):
            nonlocal name
            nonlocal player_wins
            if(player == computer):
                player_wins += 1
                return f"\n{name}, you win!"
            else:
                return f"\nSorry {name}. Better luck next time."
            
        game_result = decideWinner(player, computer)

        print (game_result)
        game_count += 1

        print(f"\nGame count: {game_count}")
        print(f"\n{name}'s wins: {player_wins}")
        print(f"\nYour winning percentage: {player_wins/game_count:.2%}")

        print(f"\nPlay again, {name}?")

        while True:
            playagain = input("\nY for Yes, \nQ to Quit.\n\n").lower()

            if playagain == 'y':
                return play_guess()
            elif playagain == 'q':
                print("Thank you for playing!")
                if __name__ == "__main__":
                    sys.exit(f"Bye {name}")
                else:
                    return
            else:
                print("Please choose betweeen 'Y' and 'Q'")
                
    return play_guess

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Session personaliszation."
    )

    parser.add_argument(
        "-n", "--name", metavar="name",
        required=True, help="The name of the person playing the game"
    )

    args = parser.parse_args()

    guessing_game = guess_number(args.name)
    guessing_game()