# 3. Predict-a-move

*Part of the [Amsterdam Chess Test archive](../../README.md). The test and its items are the work of van der Maas and Wagenmakers (2005); see [credit and citation](../../README.md#credit-and-citation).*

[← 2. Motivation questionnaire](../2_motivation/README.md) · [Overview](../../README.md) · [4. Verbal knowledge →](../4_verbal_knowledge/README.md)

**Task.** The player replays a full grandmaster game from White's side. Each of the 42 items shows the position before one of White's moves; the player drags the move they think White played, within 30 s. After each answer, the move actually played and Black's reply are shown on the board, then the next item follows. The game was Liss vs Hector, Politiken Cup (Copenhagen Open), round 5, 1996, Ruy Lopez closed (C88), 1-0. Players were also asked whether they knew the game (variable KNOWLISS), which is not part of the score.

**Structure.** 42 items: opening (1 to 12), middlegame (13 to 29), endgame (30 to 42).

**Scoring.** Moves were scored 0 to 5 by the authors' judgement of quality, not only by whether they matched the game. On items 9, 10, 23, 24 and 33 another move earns as much as or more than Liss's move. 136 moves earn points; every other move, an illegal move or no move scores 0. Maximum 92: opening 19, middlegame 45, endgame 28. The key below is the original scoring list (liss.htm) and agrees exactly with the 1998 data. FENs for all 42 positions are in [data/predict_a_move_items.csv](../../data/predict_a_move_items.csv), and every scoring move is in [data/predict_a_move_scoring.csv](../../data/predict_a_move_scoring.csv).

**The game.** Eran Liss vs Jonny Hector, Politiken Cup (18th Copenhagen Open), round 5, 1996, 1-0. The authors' own game file, [Liss.pgn](../../archive/original_site/Liss.pgn), has exactly these moves:

```
1.e4 e5 2.Nf3 Nc6 3.Bb5 a6 4.Ba4 Nf6 5.O-O Be7 6.Re1 b5 7.Bb3 Bb7 8.c3 d5 9.exd5 Nxd5 10.d4 exd4 11.cxd4 O-O 12.Nc3 Ncb4 13.a4 bxa4 14.Rxa4 Qd6 15.Ne5 Rad8 16.Qh5 Qb6 17.Be3 c5 18.dxc5 Bxc5 19.Bxc5 Qxc5 20.Ne4 Qb6 21.Ng5 h6 22.Ngxf7 Rd6 23.Nc4 Re6 24.Rf1 Qd4 25.Ncd6 Nf4 26.Nxh6+ Kh7 27.Nhf5+ Nxh5 28.Nxd4 Rxd6 29.Rxb4 Ba8 30.Ne6 Rf6 31.Rh4 g6 32.g4 Rb6 33.Bc4 Rbxe6 34.Bxe6 Rxe6 35.gxh5 g5 36.Rg4 Kh6 37.f4 Kxh5 38.Rxg5+ Kh4 39.Rg8 Bb7 40.f5 Rf6 41.Rg6 Rf8 42.f6 1-0
```

Click a board to enlarge it. Moves are in standard notation.

| Position shown | Item | Phase | Liss played | Hector replied | Moves that score (points) | Max | After the moves |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <a href="hd/P01_item.svg"><img src="hd/P01_item.svg" width="110" alt="P01"></a> | 1 | Opening | e4 | e5 | Nc3 1, b3 1, b4 1, c4 1, d4 1, e4 1, f4 1, Nf3 1, g3 1, g4 1 | 1 | [after Liss](hd/P01_after_Liss_e4.svg) · [after Hector](hd/P01_after_Hector_e5.svg) |
| <a href="hd/P02_item.svg"><img src="hd/P02_item.svg" width="110" alt="P02"></a> | 2 | Opening | Nf3 | Nc6 | Nc3 1, b3 1, d4 1, Bb5 1, Bc4 1, Be2 1, f4 1, Nf3 1, g3 1 | 1 | [after Liss](hd/P02_after_Liss_Nf3.svg) · [after Hector](hd/P02_after_Hector_Nc6.svg) |
| <a href="hd/P03_item.svg"><img src="hd/P03_item.svg" width="110" alt="P03"></a> | 3 | Opening | Bb5 | a6 | Nc3 1, d4 1, Bb5 1, Bc4 1 | 1 | [after Liss](hd/P03_after_Liss_Bb5.svg) · [after Hector](hd/P03_after_Hector_a6.svg) |
| <a href="hd/P04_item.svg"><img src="hd/P04_item.svg" width="110" alt="P04"></a> | 4 | Opening | Ba4 | Nf6 | Ba4 1, Bxc6 1 | 1 | [after Liss](hd/P04_after_Liss_Ba4.svg) · [after Hector](hd/P04_after_Hector_Nf6.svg) |
| <a href="hd/P05_item.svg"><img src="hd/P05_item.svg" width="110" alt="P05"></a> | 5 | Opening | O-O | Be7 | O-O 2, Bxc6 1, Nc3 1, c3 1, Qe2 1, d3 1 | 2 | [after Liss](hd/P05_after_Liss_O-O.svg) · [after Hector](hd/P05_after_Hector_Be7.svg) |
| <a href="hd/P06_item.svg"><img src="hd/P06_item.svg" width="110" alt="P06"></a> | 6 | Opening | Re1 | b5 | Re1 2, Bxc6 1, Nc3 1, c3 1, d3 1 | 2 | [after Liss](hd/P06_after_Liss_Re1.svg) · [after Hector](hd/P06_after_Hector_b5.svg) |
| <a href="hd/P07_item.svg"><img src="hd/P07_item.svg" width="110" alt="P07"></a> | 7 | Opening | Bb3 | Bb7 | Bb3 1 | 1 | [after Liss](hd/P07_after_Liss_Bb3.svg) · [after Hector](hd/P07_after_Hector_Bb7.svg) |
| <a href="hd/P08_item.svg"><img src="hd/P08_item.svg" width="110" alt="P08"></a> | 8 | Opening | c3 | d5 | c3 2, a4 1, Nc3 1, d3 1 | 2 | [after Liss](hd/P08_after_Liss_c3.svg) · [after Hector](hd/P08_after_Hector_d5.svg) |
| <a href="hd/P09_item.svg"><img src="hd/P09_item.svg" width="110" alt="P09"></a> | 9 | Opening | exd5 | Nxd5 | d4 2, exd5 1 | 2 | [after Liss](hd/P09_after_Liss_exd5.svg) · [after Hector](hd/P09_after_Hector_Nxd5.svg) |
| <a href="hd/P10_item.svg"><img src="hd/P10_item.svg" width="110" alt="P10"></a> | 10 | Opening | d4 | exd4 | d4 2, Nxe5 2, a4 1 | 2 | [after Liss](hd/P10_after_Liss_d4.svg) · [after Hector](hd/P10_after_Hector_exd4.svg) |
| <a href="hd/P11_item.svg"><img src="hd/P11_item.svg" width="110" alt="P11"></a> | 11 | Opening | cxd4 | O-O | cxd4 2, a4 1, Nxd4 1 | 2 | [after Liss](hd/P11_after_Liss_cxd4.svg) · [after Hector](hd/P11_after_Hector_O-O.svg) |
| <a href="hd/P12_item.svg"><img src="hd/P12_item.svg" width="110" alt="P12"></a> | 12 | Opening | Nc3 | Ncb4 | Nc3 2, a4 1, Nbd2 1 | 2 | [after Liss](hd/P12_after_Liss_Nc3.svg) · [after Hector](hd/P12_after_Hector_Ncb4.svg) |
| <a href="hd/P13_item.svg"><img src="hd/P13_item.svg" width="110" alt="P13"></a> | 13 | Middlegame | a4 | bxa4 | a4 3, Ne4 2, a3 1, Ne5 1 | 3 | [after Liss](hd/P13_after_Liss_a4.svg) · [after Hector](hd/P13_after_Hector_bxa4.svg) |
| <a href="hd/P14_item.svg"><img src="hd/P14_item.svg" width="110" alt="P14"></a> | 14 | Middlegame | Rxa4 | Qd6 | Rxa4 2, Nxa4 1 | 2 | [after Liss](hd/P14_after_Liss_Rxa4.svg) · [after Hector](hd/P14_after_Hector_Qd6.svg) |
| <a href="hd/P15_item.svg"><img src="hd/P15_item.svg" width="110" alt="P15"></a> | 15 | Middlegame | Ne5 | Rad8 | Ne5 3, Bg5 2, Ne4 2 | 3 | [after Liss](hd/P15_after_Liss_Ne5.svg) · [after Hector](hd/P15_after_Hector_Rad8.svg) |
| <a href="hd/P16_item.svg"><img src="hd/P16_item.svg" width="110" alt="P16"></a> | 16 | Middlegame | Qh5 | Qb6 | Qh5 4, Ne4 1 | 4 | [after Liss](hd/P16_after_Liss_Qh5.svg) · [after Hector](hd/P16_after_Hector_Qb6.svg) |
| <a href="hd/P17_item.svg"><img src="hd/P17_item.svg" width="110" alt="P17"></a> | 17 | Middlegame | Be3 | c5 | Be3 4, Nc4 1 | 4 | [after Liss](hd/P17_after_Liss_Be3.svg) · [after Hector](hd/P17_after_Hector_c5.svg) |
| <a href="hd/P18_item.svg"><img src="hd/P18_item.svg" width="110" alt="P18"></a> | 18 | Middlegame | dxc5 | Bxc5 | dxc5 2, Nc4 1 | 2 | [after Liss](hd/P18_after_Liss_dxc5.svg) · [after Hector](hd/P18_after_Hector_Bxc5.svg) |
| <a href="hd/P19_item.svg"><img src="hd/P19_item.svg" width="110" alt="P19"></a> | 19 | Middlegame | Bxc5 | Qxc5 | Bxc5 1, Nc4 1 | 1 | [after Liss](hd/P19_after_Liss_Bxc5.svg) · [after Hector](hd/P19_after_Hector_Qxc5.svg) |
| <a href="hd/P20_item.svg"><img src="hd/P20_item.svg" width="110" alt="P20"></a> | 20 | Middlegame | Ne4 | Qb6 | Ne4 4, Rd1 2 | 4 | [after Liss](hd/P20_after_Liss_Ne4.svg) · [after Hector](hd/P20_after_Hector_Qb6.svg) |
| <a href="hd/P21_item.svg"><img src="hd/P21_item.svg" width="110" alt="P21"></a> | 21 | Middlegame | Ng5 | h6 | Ng5 2, Raa1 1 | 2 | [after Liss](hd/P21_after_Liss_Ng5.svg) · [after Hector](hd/P21_after_Hector_h6.svg) |
| <a href="hd/P22_item.svg"><img src="hd/P22_item.svg" width="110" alt="P22"></a> | 22 | Middlegame | Ngxf7 | Rd6 | Ngxf7 2 | 2 | [after Liss](hd/P22_after_Liss_Ngxf7.svg) · [after Hector](hd/P22_after_Hector_Rd6.svg) |
| <a href="hd/P23_item.svg"><img src="hd/P23_item.svg" width="110" alt="P23"></a> | 23 | Middlegame | Nc4 | Re6 | Rf1 4, Nc4 2, Qh4 1 | 4 | [after Liss](hd/P23_after_Liss_Nc4.svg) · [after Hector](hd/P23_after_Hector_Re6.svg) |
| <a href="hd/P24_item.svg"><img src="hd/P24_item.svg" width="110" alt="P24"></a> | 24 | Middlegame | Rf1 | Qd4 | Raa1 2, Rf1 2, Qd1 2, Re2 1, Re5 1, Rxe6 1 | 2 | [after Liss](hd/P24_after_Liss_Rf1.svg) · [after Hector](hd/P24_after_Hector_Qd4.svg) |
| <a href="hd/P25_item.svg"><img src="hd/P25_item.svg" width="110" alt="P25"></a> | 25 | Middlegame | Ncd6 | Nf4 | Ncd6 3, Rxb4 2, Nce5 2, Nfe5 1 | 3 | [after Liss](hd/P25_after_Liss_Ncd6.svg) · [after Hector](hd/P25_after_Hector_Nf4.svg) |
| <a href="hd/P26_item.svg"><img src="hd/P26_item.svg" width="110" alt="P26"></a> | 26 | Middlegame | Nxh6+ | Kh7 | Nxh6+ 5, Nf5 3, Qf5 3 | 5 | [after Liss](hd/P26_after_Liss_Nxh6.svg) · [after Hector](hd/P26_after_Hector_Kh7.svg) |
| <a href="hd/P27_item.svg"><img src="hd/P27_item.svg" width="110" alt="P27"></a> | 27 | Middlegame | Nhf5+ | Nxh5 | Nhf5+ 2 | 2 | [after Liss](hd/P27_after_Liss_Nhf5.svg) · [after Hector](hd/P27_after_Hector_Nxh5.svg) |
| <a href="hd/P28_item.svg"><img src="hd/P28_item.svg" width="110" alt="P28"></a> | 28 | Middlegame | Nxd4 | Rxd6 | Nxd4 1 | 1 | [after Liss](hd/P28_after_Liss_Nxd4.svg) · [after Hector](hd/P28_after_Hector_Rxd6.svg) |
| <a href="hd/P29_item.svg"><img src="hd/P29_item.svg" width="110" alt="P29"></a> | 29 | Middlegame | Rxb4 | Ba8 | Rxb4 1 | 1 | [after Liss](hd/P29_after_Liss_Rxb4.svg) · [after Hector](hd/P29_after_Hector_Ba8.svg) |
| <a href="hd/P30_item.svg"><img src="hd/P30_item.svg" width="110" alt="P30"></a> | 30 | Endgame | Ne6 | Rf6 | Ne6 3, Re1 2, g3 2, Bc2+ 1, Nc2 1, Ra1 1, Rd1 1, f3 1 | 3 | [after Liss](hd/P30_after_Liss_Ne6.svg) · [after Hector](hd/P30_after_Hector_Rf6.svg) |
| <a href="hd/P31_item.svg"><img src="hd/P31_item.svg" width="110" alt="P31"></a> | 31 | Endgame | Rh4 | g6 | Rh4 3, Rb8 2, Re1 2, g4 2, Bc2+ 1, Nc5 1, Nc7 1, Ng5+ 1 | 3 | [after Liss](hd/P31_after_Liss_Rh4.svg) · [after Hector](hd/P31_after_Hector_g6.svg) |
| <a href="hd/P32_item.svg"><img src="hd/P32_item.svg" width="110" alt="P32"></a> | 32 | Endgame | g4 | Rb6 | g4 2, Re1 1 | 2 | [after Liss](hd/P32_after_Liss_g4.svg) · [after Hector](hd/P32_after_Hector_Rb6.svg) |
| <a href="hd/P33_item.svg"><img src="hd/P33_item.svg" width="110" alt="P33"></a> | 33 | Endgame | Bc4 | Rbxe6 | Rh3 2, Bc4 1, Nc5 1 | 2 | [after Liss](hd/P33_after_Liss_Bc4.svg) · [after Hector](hd/P33_after_Hector_Rbxe6.svg) |
| <a href="hd/P34_item.svg"><img src="hd/P34_item.svg" width="110" alt="P34"></a> | 34 | Endgame | Bxe6 | Rxe6 | Bxe6 1 | 1 | [after Liss](hd/P34_after_Liss_Bxe6.svg) · [after Hector](hd/P34_after_Hector_Rxe6.svg) |
| <a href="hd/P35_item.svg"><img src="hd/P35_item.svg" width="110" alt="P35"></a> | 35 | Endgame | gxh5 | g5 | f4 2, gxh5 1 | 2 | [after Liss](hd/P35_after_Liss_gxh5.svg) · [after Hector](hd/P35_after_Hector_g5.svg) |
| <a href="hd/P36_item.svg"><img src="hd/P36_item.svg" width="110" alt="P36"></a> | 36 | Endgame | Rg4 | Kh6 | Rg4 2, Ra4 1, Rb4 1, Rc4 1, Rd4 1, Rh3 1 | 2 | [after Liss](hd/P36_after_Liss_Rg4.svg) · [after Hector](hd/P36_after_Hector_Kh6.svg) |
| <a href="hd/P37_item.svg"><img src="hd/P37_item.svg" width="110" alt="P37"></a> | 37 | Endgame | f4 | Kxh5 | f4 3, h4 1 | 3 | [after Liss](hd/P37_after_Liss_f4.svg) · [after Hector](hd/P37_after_Hector_Kxh5.svg) |
| <a href="hd/P38_item.svg"><img src="hd/P38_item.svg" width="110" alt="P38"></a> | 38 | Endgame | Rxg5+ | Kh4 | Rxg5+ 1 | 1 | [after Liss](hd/P38_after_Liss_Rxg5.svg) · [after Hector](hd/P38_after_Hector_Kh4.svg) |
| <a href="hd/P39_item.svg"><img src="hd/P39_item.svg" width="110" alt="P39"></a> | 39 | Endgame | Rg8 | Bb7 | Rg8 3, f5 2, Rg3 1, Rg7 1 | 3 | [after Liss](hd/P39_after_Liss_Rg8.svg) · [after Hector](hd/P39_after_Hector_Bb7.svg) |
| <a href="hd/P40_item.svg"><img src="hd/P40_item.svg" width="110" alt="P40"></a> | 40 | Endgame | f5 | Rf6 | f5 2 | 2 | [after Liss](hd/P40_after_Liss_f5.svg) · [after Hector](hd/P40_after_Hector_Rf6.svg) |
| <a href="hd/P41_item.svg"><img src="hd/P41_item.svg" width="110" alt="P41"></a> | 41 | Endgame | Rg6 | Rf8 | Rg6 2, Rf4+ 1 | 2 | [after Liss](hd/P41_after_Liss_Rg6.svg) · [after Hector](hd/P41_after_Hector_Rf8.svg) |
| <a href="hd/P42_item.svg"><img src="hd/P42_item.svg" width="110" alt="P42"></a> | 42 | Endgame | f6 | (Black resigns) | f6 2, Rf4+ 1, Rg7 1 | 2 | [after Liss](hd/P42_after_Liss_f6.svg) |

**1998 answers.** [data/responses_1998/predict_a_move_choices.csv](../../data/responses_1998/predict_a_move_choices.csv) lists every move chosen on each item, with its points and the players' mean Elo and response time; [item_summary.csv](../../data/responses_1998/item_summary.csv) gives each item's mean score, response time and correlation with Elo.

---

[← 2. Motivation questionnaire](../2_motivation/README.md) · [Overview](../../README.md) · [4. Verbal knowledge →](../4_verbal_knowledge/README.md)
