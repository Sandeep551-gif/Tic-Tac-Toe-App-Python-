"""
Web-based Tic-Tac-Toe app using Flask.

How to run (from this folder):
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000 in your browser.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

Player = Literal["X", "O"]
Cell = Literal["X", "O", " "]


@dataclass
class GameState:
    board: list[list[Cell]]
    current_player: Player
    winner: str | None  # "X", "O", "draw", or None


def create_empty_board() -> list[list[Cell]]:
    return [[" " for _ in range(3)] for _ in range(3)]


def check_winner(board: list[list[Cell]]) -> str | None:
    lines: list[list[Cell]] = []

    # Rows and columns
    for i in range(3):
        lines.append(board[i])
        lines.append([board[0][i], board[1][i], board[2][i]])

    # Diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] != " " and line.count(line[0]) == 3:
            return line[0]

    if all(cell != " " for row in board for cell in row):
        return "draw"

    return None


def new_game_state() -> GameState:
    return GameState(board=create_empty_board(), current_player="X", winner=None)


def apply_move(state: GameState, row: int, col: int) -> GameState:
    if state.winner is not None:
        return state  # game already finished

    if not (0 <= row < 3 and 0 <= col < 3):
        return state

    if state.board[row][col] != " ":
        return state

    state.board[row][col] = state.current_player
    winner = check_winner(state.board)
    if winner is not None:
        state.winner = winner
    else:
        state.current_player = "O" if state.current_player == "X" else "X"

    return state


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/new-game", methods=["POST"])
def api_new_game():
    state = new_game_state()
    return jsonify(
        {
            "board": state.board,
            "currentPlayer": state.current_player,
            "winner": state.winner,
        }
    )


@app.route("/api/move", methods=["POST"])
def api_move():
    data = request.get_json(force=True) or {}
    board = data.get("board")
    current_player = data.get("currentPlayer")
    row = data.get("row")
    col = data.get("col")

    if not isinstance(board, list) or current_player not in {"X", "O"}:
        return jsonify({"error": "Invalid game state"}), 400

    # Normalize board to Cell type and pad/truncate to 3x3 for safety
    norm_board: list[list[Cell]] = []
    for r in range(3):
        row_cells: list[Cell] = []
        for c in range(3):
            try:
                val = board[r][c]
            except Exception:
                val = " "
            row_cells.append("X" if val == "X" else "O" if val == "O" else " ")
        norm_board.append(row_cells)

    state = GameState(board=norm_board, current_player=current_player, winner=None)
    state = apply_move(state, int(row), int(col))

    return jsonify(
        {
            "board": state.board,
            "currentPlayer": state.current_player,
            "winner": state.winner,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)


