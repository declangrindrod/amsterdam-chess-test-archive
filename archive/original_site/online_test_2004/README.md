# The 2004 online chess test (problems.dat)

*Part of the [Amsterdam Chess Test archive](../../../README.md). The positions are ACT items, the work of van der Maas and Wagenmakers (2005); see [licence and rights](../../../README.md#licence-and-rights).*

`problems.dat` (dated July 2004) is the problem file of the "chess test (under construction)" that the ACT page linked to. It was not on the archived web pages; it comes from the copy of the site that Han van der Maas sent in December 2026 (see [the authors' copy](../README.md#the-authors-copy-december-2026)). It is kept here unchanged.

## What it is

The file is a settings file for ChessWorld Partner, software that ran chess quizzes online through ChessWorld (very-best.de). Each problem gives a position in FEN (a one line text code for a chess position), White to move, and five answer choices. The right choice is worth 15 points and the others 0. So this version was **multiple choice**, unlike the 1998 ACT, where players dragged a move on the board.

* 31 problems are defined, all tactical. Problem 1 is a practice item (king and rook against king, answer Rh8 mate) that is not from the ACT.
* The file header counts problems 2 to 30 as the contest (ContestStart = 2, ContestAvail = 30, ContestEnd = 30), although problem 31 is also defined.
* No positional or endgame items are used.

## How it relates to the ACT

Every scored problem is an ACT tactical item, taken from both choose-a-move forms. Each position and key was compared with [data/choose_a_move_items.csv](../../../data/choose_a_move_items.csv), and each key was checked for legality with python-chess.

* 28 of the 30 positions are exactly ACT items.
* Two are ACT items with a small change to the position:
  * Problem 26 is **B17** without White's rook on e6. Its key, written with the German letter T for rook (Txc6+), is still B17's solution, Rxc6+.
  * Problem 28 is **A16** with White's king on b1 and rook on c1, instead of king on c1 and rook on d1. Its key, Qg6, is still A16's solution.
* One key disagrees with the ACT: problem 20 is position **B12**, keyed Qe5+, but that move is illegal in the position. The ACT solution is Qd5+. This is most likely a typing error in the file.
* Every other key is the ACT solution. The file writes a mate as a check ("+" where "#" would be exact).

ACT tactical items not used: A01, A02, A03, A05, A15, A17, A20, B01, B16 and B18.

| Problem | ACT item | Key in the file | ACT solution | Note |
| --- | --- | --- | --- | --- |
| 1 | none | Rh8 | | Practice item |
| 2 | B02 | bxa7 | bxa7 | |
| 3 | B05 | Re7+ | Re7+ | |
| 4 | B04 | Qxf6+ | Qxf6# | |
| 5 | B03 | Qh7+ | Qh7# | |
| 6 | B07 | Nf6+ | Nf6+ | |
| 7 | B06 | Bxd6+ | Bxd6+ | |
| 8 | A04 | Rh1+ | Rh1+ | |
| 9 | A06 | Rxe5 | Rxe5 | |
| 10 | A07 | Rh7+ | Rh7+ | |
| 11 | B08 | Qxh5+ | Qxh5+ | |
| 12 | B10 | Nf6+ | Nf6+ | |
| 13 | B15 | Qxf5 | Qxf5 | |
| 14 | A11 | Rf7 | Rf7 | |
| 15 | A08 | c6+ | c6+ | |
| 16 | B11 | Qd8+ | Qd8+ | |
| 17 | B13 | Rh8+ | Rh8+ | |
| 18 | A09 | Re4 | Re4 | |
| 19 | A13 | Rxg7 | Rxg7 | |
| 20 | B12 | Qe5+ | Qd5+ | Key is illegal; most likely a typing error |
| 21 | B09 | Rd7+ | Rd7+ | |
| 22 | B14 | Qb7 | Qb7 | |
| 23 | A10 | Qh8+ | Qh8+ | |
| 24 | A14 | Qxe7+ | Qxe7+ | |
| 25 | B19 | Nxe6 | Nxe6 | |
| 26 | B17 (changed) | Txc6+ | Rxc6+ | White rook on e6 removed |
| 27 | A12 | Rd8+ | Rd8+ | |
| 28 | A16 (changed) | Qg6 | Qg6 | White king and rook shifted one file |
| 29 | A18 | Rxa6 | Rxa6 | |
| 30 | A19 | Bd2 | Bd2 | |
| 31 | B20 | a4 | a4 | Beyond ContestEnd in the header |

## What it is not

This is not the ACT-II, the later adaptive version of the test (Maris and van der Maas, 2012), whose items are not part of this archive.
