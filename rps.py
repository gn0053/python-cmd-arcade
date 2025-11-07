import sys
import random
from enum import Enum

def rps(name="Guest Player"):
    game_count = 0
    player_wins = 0
    python_wins = 0
    print (f"\n\nLet's play Rock, Paper, and Scissors {name}\n")
    class RPS(Enum):
        ROCK = 1
        PAPER = 2
        SCISSORS = 3

    def play_rps():
        nonlocal game_count
        nonlocal player_wins
        nonlocal python_wins

        player_choice = input(
            "\nPlease enter\n1 for Rock, \n2 for Paper, or\n3 for Scissors\n\n"
        )

        if int(player_choice) not in [1,2,3]:
            print(f"\n{name}, the choice are 1, 2, and 3")
            return play_rps()
        
        choice = int(player_choice)
        computer_choice = int(random.choice("123"))

        print(f"\n{name}, you chose {str(RPS(choice)).replace("RPS.", "").title()}")
        print(f"Python chose {str(RPS(computer_choice)).replace("RPS.", "").title()}")
        
        def check_winner(player, computer):
            nonlocal game_count
            nonlocal player_wins
            nonlocal python_wins
            if player == 1 and computer == 3:
                player_wins += 1
                return f"{name}, you win!"
            
            elif player == 2 and computer == 1:
                player_wins += 1
                return f"{name}, you win!"
            elif player == 3 and computer == 2:
                player_wins += 1
                return f"{name}, you win!"
            elif player == computer:
                player_wins += 1
                return "It's a tie!"
            else:
                python_wins += 1
                return f"\nPython wins!\nSorry {name}"
            
        game_result = check_winner(choice, computer_choice)
        print (game_result)
        game_count += 1

        print(f"\nGame count: {game_count}")
        print(f"{name}'s wins: {player_wins}")
        print(f"Python wins: {python_wins}")

        print (f"\nPlay again {name}?")

        while True:
            playagain = input("\nY for Yes\nQ to Quit\n\n").lower()
            if playagain not in ['y', 'q']:
                continue
            else:
                break

        if playagain  == 'y':
            return play_rps()
        else:
            print("Thanks you for playing!")
            if __name__ == "__main__":
                sys.exit(f"Bye {name}")
            else:
                return

    return play_rps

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

    rock_paper_scissors = rps(args.name)
    rock_paper_scissors()