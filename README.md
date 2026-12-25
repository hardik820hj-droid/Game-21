# 21 Number Game

A command-line Python game where you play against the computer. Players take turns counting upward, and **whoever says 21 loses**.

## Features

- Player vs. Computer
- Choose to go first or second
- The computer uses a multiple-of-4 strategy
- Checks that the numbers entered are consecutive

## Requirements

- Python 3.9 or newer
- No external libraries

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python twenty_one.py
```

On some systems, use `python3` instead of `python`.

## How to Play

1. Type `Yes` to start.
2. Type `F` to take the first turn, or `S` to take the second.
3. On each turn, enter 1 to 3 consecutive numbers, continuing from the last number. Start from 1 if you go first.
4. The player forced to say 21 loses.

## Sample Gameplay

```text
Your Turn.
How many numbers do you wish to enter? (1-3)
> 2
Enter your numbers:
> 1
> 2

Computer's Turn:
Numbers after computer's turn: [1, 2, 3, 4]
```

## The Strategy

A player who can always end their turn on a multiple of 4 (4, 8, 12, 16, 20) can force the opponent to say 21. If you go first, the computer can always do this. If you go second, you can.

## Concepts Used

Functions, loops, conditionals, lists, type hints and user input.

## Possible Improvements

- Handle non-numeric input without crashing
- Require the count to start at 1
- Enforce the 1 to 3 limit when the player goes second
- Add a "play again" option
