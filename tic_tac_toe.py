"""
Simple console-based Tic-Tac-Toe game in Python.

How to run (from this folder):
    python tic_tac_toe.py
"""

from __future__ import annotations


def create_board() -> list[list[str]]:
    """Create a 3x3 tic-tac-toe board initialized with spaces."""
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board: list[list[str]]) -> None:
    """Print the current state of the board in a user-friendly format."""
    print("\n   1   2   3")
    for i, row in enumerate(board, start=1):
        row_str = " | ".join(row)
        print(f"{i}  {row_str}")
        if i < 3:
            print("  ---+---+---")
    print()


def is_valid_move(board: list[list[str]], row: int, col: int) -> bool:
    """Check if the move is within bounds and the cell is empty."""
    if row < 0 or row >= 3 or col < 0 or col >= 3:
        return False
    return board[row][col] == " "


def check_winner(board: list[list[str]]) -> str | None:
    """Return 'X' or 'O' if there's a winner, 'draw' if board full, otherwise None."""
    lines = []

    # Rows and columns
    for i in range(3):
        lines.append(board[i])  # rows
        lines.append([board[0][i], board[1][i], board[2][i]])  # columns

    # Diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] != " " and line.count(line[0]) == 3:
            return line[0]

    # Check for draw (no empty spaces)
    if all(cell != " " for row in board for cell in row):
        return "draw"

    return None


def get_move(player: str) -> tuple[int, int]:
    """
    Ask the current player for their move.

    Returns:
        (row_index, col_index) both zero-based.
    """
    while True:
        raw = input(f"Player {player}, enter your move as row,col (e.g. 1,3): ").strip()
        try:
            row_str, col_str = [x.strip() for x in raw.split(",")]
            row = int(row_str) - 1
            col = int(col_str) - 1
            return row, col
        except (ValueError, IndexError):
            print("Invalid format. Please enter row and column like '2,3'.")


def play_game() -> None:
    """Main loop for a single game."""
    board = create_board()
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Players take turns entering positions as row,col (1-3).")

    while True:
        print_board(board)
        row, col = get_move(current_player)

        if not is_valid_move(board, row, col):
            print("That move is not valid (out of range or already taken). Try again.")
            continue

        board[row][col] = current_player
        result = check_winner(board)

        if result == "X" or result == "O":
            print_board(board)
            print(f"Player {result} wins! 🎉")
            break
        elif result == "draw":
            print_board(board)
            print("It's a draw!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"


def ask_play_again() -> bool:
    """Ask the user if they want to play another game."""
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please answer with 'y' or 'n'.")


def main() -> None:
    """Entry point for the Tic-Tac-Toe application."""
    while True:
        play_game()
        if not ask_play_again():
            print("Thanks for playing Tic-Tac-Toe. Goodbye!")
            break


if __name__ == "__main__":
    main()


