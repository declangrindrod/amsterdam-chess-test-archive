"""Check the item data in data/ for internal consistency.

Usage:
    python scripts/check_data.py

Checks:
  * every position is a legal chess position: exactly one king per side, and
    the side not to move is not in check (the random recall positions may
    have pawns on the first or last rank);
  * every choose-a-move solution is a legal move for White, and its standard
    notation matches the data;
  * every recall probe square holds the recorded correct answer;
  * the predict-a-move positions follow the game move by move, and every move
    in the scoring list is legal in its position; maximum scores total 92;
  * the verbal knowledge key matches the key printed in the item files, and
    15 motivation items are reverse scored;
  * every image path in the data exists.

Exits with status 1 if any check fails. Requires python-chess.
"""
import csv
import sys
from pathlib import Path

import chess

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PUBLISHED_VERBAL_KEY = "1,1,1,3,2,4,2,4,2,3,2,4,2,3,3,2,2,1"
failures = []


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(condition, message):
    if not condition:
        failures.append(message)


def valid_position(fen, label, random_position=False):
    board = chess.Board(fen)
    status = board.status()
    if random_position:
        # The random recall positions place pieces at random, so pawns on the
        # first or last rank are expected there; kings and check still apply.
        status &= ~chess.STATUS_PAWNS_ON_BACKRANK
    check(status == chess.STATUS_VALID, f"{label}: position not valid ({status!r})")
    return board


def main():
    # Choose-a-move A and B
    for r in read_csv("choose_a_move_items.csv"):
        label = f"choose-a-move {r['form']}{r['item']}"
        board = valid_position(r["fen"], label)
        check(board.turn == chess.WHITE, f"{label}: not White to move")
        move = chess.Move.from_uci(r["solution"].replace("-", ""))
        if move not in board.legal_moves:
            move = chess.Move.from_uci(r["solution"].replace("-", "") + "q")  # A31: promotion, queen assumed
        check(move in board.legal_moves, f"{label}: solution {r['solution']} is not legal")
        if move in board.legal_moves:
            check(board.san(move) == r["solution_san"], f"{label}: SAN {board.san(move)} != {r['solution_san']}")
        for col in ("original_image", "hd_image"):
            check((ROOT / r[col]).exists(), f"{label}: missing {r[col]}")

    # Recall
    names = {"k": chess.KING, "q": chess.QUEEN, "r": chess.ROOK, "b": chess.BISHOP, "n": chess.KNIGHT, "p": chess.PAWN}
    for r in read_csv("recall_items.csv"):
        label = f"recall {r['item']}"
        board = valid_position(r["fen"], label, random_position=r["position_code"].startswith("r"))
        piece = board.piece_at(chess.parse_square(r["probe_square"]))
        code = r["correct_answer_code"]
        if code == "empty":
            check(piece is None, f"{label}: probe square {r['probe_square']} is not empty")
        else:
            expected = chess.Piece(names[code[1]], code[0] == "w")
            check(piece == expected, f"{label}: probe square holds {piece}, expected {expected}")
        for col in ("original_image", "hd_image"):
            check((ROOT / r[col]).exists(), f"{label}: missing {r[col]}")

    # Predict-a-move
    items = read_csv("predict_a_move_items.csv")
    scoring = read_csv("predict_a_move_scoring.csv")
    board = chess.Board()
    for r in items:
        label = f"predict-a-move {r['item']}"
        check(board.fen() == r["fen"], f"{label}: position does not follow from the game")
        board = chess.Board(r["fen"])
        moves = [s for s in scoring if s["item"] == r["item"]]
        for s in moves:
            try:
                board.parse_san(s["move"])
            except ValueError:
                failures.append(f"{label}: scoring move {s['move']} is not legal")
        check(max(int(s["points"]) for s in moves) == int(r["max_points"]), f"{label}: maximum points do not match")
        board.push_san(r["liss_move"])
        if r["hector_reply"]:
            board.push_san(r["hector_reply"])
    check(sum(int(r["max_points"]) for r in items) == 92, "predict-a-move: maximum scores do not total 92")
    check(len(scoring) == 136, "predict-a-move: scoring list does not have 136 moves")

    # Verbal knowledge and motivation
    vk = read_csv("verbal_knowledge_items.csv")
    check(",".join(r["key_number"] for r in vk) == PUBLISHED_VERBAL_KEY, "verbal knowledge: key differs from the item files")
    mo = read_csv("motivation_items.csv")
    check(sum(r["reversed"] == "Yes" for r in mo) == 15, "motivation: expected 15 reverse scored items")

    if failures:
        print("\n".join(failures))
        print(f"{len(failures)} problem(s) found")
        return 1
    print("All checks passed: 80 choose-a-move, 18 recall and 42 predict-a-move positions, "
          "136 scoring moves, verbal key and motivation keying.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
