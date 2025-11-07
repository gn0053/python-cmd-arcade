import sys
from rps import rps
from guess_my_number import guess_number

def arcade(name="Guest Player"):
    print(f"\n\n{name}, Welcome to the Arcade!")

    def arcade_start():
        nonlocal name

        game_choice = input("\n\nPlease choose a game:\n1 = Rock Paper Scissors\n2 = Guess My Number\n\nOr enter 'x' to exit the Arcade.\n").lower()

        if game_choice not in ['1', '2', 'x']:
            print (f"{name}, there are only three choices.")
            return arcade_start()
        
        if game_choice == '1':
            reock_paper_scissor = rps(name)
            reock_paper_scissor()
            return arcade_start()
        
        elif game_choice == '2':
            guessing_game = guess_number(args.name)
            guessing_game()
            return arcade_start()

        elif game_choice == 'x':
            if __name__ == "__main__":
                print("Thank you for playing!")
                if __name__ == "__main__":
                    sys.exit(f"Bye {name}")
                else:
                    return
    return arcade_start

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
    name = args.name
    init = arcade(name)
    init()
    

