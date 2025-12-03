let state = null;

async function newGame() {
  const res = await fetch("/api/new-game", { method: "POST" });
  state = await res.json();
  render();
}

async function sendMove(row, col) {
  if (!state || state.winner) return;

  const res = await fetch("/api/move", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      board: state.board,
      currentPlayer: state.currentPlayer,
      row,
      col,
    }),
  });

  state = await res.json();
  render();
}

function render() {
  const boardEl = document.getElementById("board");
  const statusEl = document.getElementById("status");

  boardEl.innerHTML = "";

  state.board.forEach((row, rIdx) => {
    row.forEach((cell, cIdx) => {
      const div = document.createElement("div");
      div.className = "cell";
      if (cell === "X") div.classList.add("x");
      if (cell === "O") div.classList.add("o");
      div.textContent = cell === " " ? "" : cell;

      if (!state.winner && cell === " ") {
        div.addEventListener("click", () => sendMove(rIdx, cIdx));
      } else {
        div.classList.add("disabled");
      }

      boardEl.appendChild(div);
    });
  });

  if (!state.winner) {
    statusEl.textContent = `Current player: ${state.currentPlayer}`;
  } else if (state.winner === "draw") {
    statusEl.textContent = "It's a draw!";
  } else {
    statusEl.textContent = `Player ${state.winner} wins!`;
  }
}

document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("reset-btn").addEventListener("click", newGame);
  newGame();
});


