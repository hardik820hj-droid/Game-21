def nearest_multiple(num: int) -> int:
    """Return the next multiple of 4 (used for the computer's strategy)."""
    if num >= 4:
        return num + (4 - (num % 4))
    return 4


def lose_game() -> None:
    """Print the losing message and terminate the program."""
    print("\n\nYOU LOSE!")
    print("Better luck next time!")
    exit(0)


def check_consecutive(numbers: list[int]) -> bool:
    """Verify that all numbers in the list increase by exactly 1."""
    for i in range(1, len(numbers)):
        if numbers[i] - numbers[i - 1] != 1:
            return False
    return True


def start_game() -> None:
    """Run a single round of Player vs. Computer 21 Number Game."""
    board: list[int] = []
    last = 0

    while True:
        print("Enter 'F' to take the first chance.")
        print("Enter 'S' to take the second chance.")
        chance = input("> ").strip().upper()

        if chance == "F":
            while True:
                if last == 20:
                    lose_game()

                print("\nYour Turn.")
                count = int(input("How many numbers do you wish to enter? (1-3)\n> "))

                if 1 <= count <= 3:
                    comp_count = 4 - count
                else:
                    print("Wrong input. You are disqualified from the game.")
                    lose_game()

                print("Enter your numbers:")
                for _ in range(count):
                    board.append(int(input("> ")))

                last = board[-1]

                if not check_consecutive(board):
                    print("\nYou did not enter consecutive integers.")
                    lose_game()

                if last == 21:
                    lose_game()

                print("\nComputer's Turn:")
                for step in range(1, comp_count + 1):
                    board.append(last + step)

                print("Numbers after computer's turn:", board)
                last = board[-1]

        elif chance == "S":
            comp_count = 1
            last = 0

            while last < 20:
                print("\nComputer's Turn:")
                for step in range(1, comp_count + 1):
                    board.append(last + step)

                print("Numbers after computer's turn:", board)

                if board[-1] == 20:
                    lose_game()

                print("\nYour Turn.")
                count = int(input("How many numbers do you wish to enter? (1-3)\n> "))

                print("Enter your numbers:")
                for _ in range(count):
                    board.append(int(input("> ")))

                last = board[-1]

                if not check_consecutive(board):
                    print("\nYou did not enter consecutive integers.")
                    lose_game()

                near = nearest_multiple(last)
                comp_count = near - last
                if comp_count == 4:
                    comp_count = 3

            print("\n\nCONGRATULATIONS!!!")
            print("YOU WON!")
            exit(0)

        else:
            print("Wrong choice. Please enter F or S.")


def main() -> None:
    while True:
        print("\nPlayer 2 is Computer.")
        ans = input("Do you want to play the 21 number game? (Yes / No)\n> ").strip().lower()

        if ans == "yes":
            start_game()
        else:
            quit_ans = input("Do you want to quit the game? (Yes / No)\n> ").strip().lower()
            if quit_ans == "yes":
                print("You are quitting the game...")
                exit(0)
            elif quit_ans == "no":
                print("Continuing...")
            else:
                print("Wrong choice")


if __name__ == "__main__":
    main()