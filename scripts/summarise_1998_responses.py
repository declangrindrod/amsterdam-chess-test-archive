"""Summarise the 1998 ACT answers into the CSV files in data/responses_1998/.

Input: opennkweb.sav, the 1998 ACT data file (259 players) published by
van der Maas and Wagenmakers on their Chess Psychology page. It is not
included in this repository; see docs/wayback_links.md for where to find it.

Usage:
    python scripts/summarise_1998_responses.py path/to/opennkweb.sav

Requires pyreadstat, pandas and python-chess (see scripts/requirements.txt).

Every summary uses all players who have an answer recorded for that item.
Mean Elo is taken over the players in that group who have an Elo rating
(variable ELO: Dutch national rating for Dutch players, FIDE for others).
Response times are in seconds.
"""
import csv
import math
import sys
from pathlib import Path

import chess
import pandas as pd
import pyreadstat

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = DATA / "responses_1998"
PIECES = {"k": "king", "q": "queen", "r": "rook", "b": "bishop", "n": "knight", "p": "pawn"}
BOXES = {1: "fully disagree", 2: "disagree", 3: "neutral", 4: "agree", 5: "fully agree"}


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {name}: {len(rows)} rows")


def mean(series):
    s = series.dropna()
    return round(float(s.mean()), 1) if len(s) else ""


def corr_with_elo(df, col):
    d = df[[col, "ELO"]].dropna()
    if len(d) < 3 or d[col].std() == 0:
        return ""
    return round(float(d[col].corr(d["ELO"])), 2)


def san(fen, move):
    """Standard notation for a from-to move, or '' if it is not legal there."""
    try:
        m = chess.Move.from_uci(move.replace("-", ""))
        board = chess.Board(fen)
        if m not in board.legal_moves:
            m = chess.Move.from_uci(move.replace("-", "") + "q")  # promotion
        return board.san(m) if m in board.legal_moves else ""
    except ValueError:
        return ""


def move_choices(df, items, move_col, rt_col, score_col, fen_of, key_of, label):
    rows, summary = [], []
    for item in items:
        mv, rt, sc = f"{move_col}{item}", f"{rt_col}{item}", f"{score_col}{item}"
        answered = df[df[sc].notna()]
        for move, g in answered.groupby(mv):
            rows.append([*label(item), move, san(fen_of(item), move), key_of(item, move, g[sc]),
                         len(g), g["ELO"].notna().sum(), mean(g["ELO"]), mean(g[rt])])
        summary.append([*label(item), len(answered), round(float(answered[sc].mean()), 3),
                        mean(answered[rt]), corr_with_elo(answered, sc)])
    return rows, summary


def main(sav):
    df, _ = pyreadstat.read_sav(sav)
    item_summary = []

    # Choose-a-move A and B
    cam = read_csv("choose_a_move_items.csv")
    rows = []
    for form in "AB":
        info = {int(r["item"]): r for r in cam if r["form"] == form}
        r, s = move_choices(
            df, range(1, 41), f"{form}M", f"{form}R", form,
            fen_of=lambda i: info[i]["fen"],
            key_of=lambda i, m, sc: "yes" if m == info[i]["solution"] else "no",
            label=lambda i, f=form: [f, i])
        rows += r
        item_summary += [["choose_a_move", *x] for x in s]
    write_csv("choose_a_move_choices.csv",
              ["form", "item", "move", "move_san", "correct", "n_players", "n_with_elo", "mean_elo", "mean_rt_s"], rows)

    # Predict-a-move (points per move from the data, which match the published scoring list)
    pred = {int(r["item"]): r for r in read_csv("predict_a_move_items.csv")}
    r, s = move_choices(
        df, range(1, 43), "LIM", "LIR", "LIS",
        fen_of=lambda i: pred[i]["fen"],
        key_of=lambda i, m, sc: int(sc.max()),
        label=lambda i: [i])
    write_csv("predict_a_move_choices.csv",
              ["item", "move", "move_san", "points", "n_players", "n_with_elo", "mean_elo", "mean_rt_s"], r)
    item_summary += [["predict_a_move", "", *x] for x in s]

    # Recall
    rec = {int(r["item"]): r for r in read_csv("recall_items.csv")}
    rows = []
    for i in range(1, 19):
        answered = df[df[f"MEMS{i}"].notna() & (df[f"MEMS{i}"] != "")]
        for ans, g in answered.groupby(f"MEMS{i}"):
            name = ("white " if ans[0] == "w" else "black ") + PIECES[ans[1]] if ans[:1] in ("w", "b") and len(ans) == 2 \
                else {"empty": "empty", "miss": "no answer", "late": "too late"}.get(ans, ans)
            correct = "yes" if ans == rec[i]["correct_answer_code"] else "no"
            rows.append([i, ans, name, correct, len(g), g["ELO"].notna().sum(), mean(g["ELO"]), mean(g[f"MEMR{i}"])])
        scored = df[df[f"MEM{i}"].notna()]
        item_summary.append(["recall", "", i, len(scored), round(float(scored[f"MEM{i}"].mean()), 3),
                             mean(scored[f"MEMR{i}"]), corr_with_elo(scored, f"MEM{i}")])
    write_csv("recall_answers.csv",
              ["item", "answer_code", "answer", "correct", "n_players", "n_with_elo", "mean_elo", "mean_rt_s"], rows)

    # Verbal knowledge (answer code 5 = no answer within 15 s)
    vk = {int(r["item"]): r for r in read_csv("verbal_knowledge_items.csv")}
    rows = []
    for i in range(1, 19):
        answered = df[df[f"KN{i}"].notna()]
        for code, g in answered.groupby(f"KN{i}"):
            code = int(code)
            option = "abcd"[code - 1] if 1 <= code <= 4 else "no answer"
            text = vk[i][f"option_{option}"] if code <= 4 else ""
            rows.append([i, code, option, text, "yes" if code == int(vk[i]["key_number"]) else "no",
                         len(g), g["ELO"].notna().sum(), mean(g["ELO"]), mean(g[f"KNR{i}"])])
        item_summary.append(["verbal_knowledge", "", i, len(answered), round(float(answered[f"KNS{i}"].mean()), 3),
                             mean(answered[f"KNR{i}"]), corr_with_elo(answered, f"KNS{i}")])
    write_csv("verbal_knowledge_answers.csv",
              ["item", "answer_code", "option", "option_text", "correct", "n_players", "n_with_elo", "mean_elo", "mean_rt_s"], rows)

    # Motivation: SP holds the score after reverse scoring (1 to 5); SPS is 0 when no answer was given
    mo = {int(r["item"]): r for r in read_csv("motivation_items.csv")}
    rows = []
    for i in range(1, 31):
        answered = df[df[f"SPS{i}"].notna()]
        rev = mo[i]["reversed"] == "Yes"
        for score, g in answered.groupby(f"SPS{i}"):
            score = int(score)
            box = "no answer" if score == 0 else BOXES[6 - score if rev else score]
            rows.append([i, score, box, len(g), g["ELO"].notna().sum(), mean(g["ELO"]), mean(g[f"SPR{i}"])])
        given = answered[answered[f"SPS{i}"] > 0]
        item_summary.append(["motivation", "", i, len(given), round(float(given[f"SPS{i}"].mean()), 3),
                             mean(given[f"SPR{i}"]), corr_with_elo(given, f"SPS{i}")])
    write_csv("motivation_answers.csv",
              ["item", "score", "box_ticked", "n_players", "n_with_elo", "mean_elo", "mean_rt_s"], rows)

    write_csv("item_summary.csv",
              ["subtest", "form", "item", "n_players", "mean_score", "mean_rt_s", "r_with_elo"],
              [[s[0], s[1], s[2], s[3], s[4], s[5], s[6]] for s in item_summary])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
