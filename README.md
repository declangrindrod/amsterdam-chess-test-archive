# Amsterdam Chess Test (ACT) archive

> **The Amsterdam Chess Test was created by Han L. J. van der Maas and Eric-Jan Wagenmakers at the University of Amsterdam.** They designed the test and its six subtests, selected and set the items, wrote the scoring keys and drew the original diagrams. Of the 80 choose-a-move positions, 66 come from published problem books, credited [below](#the-positions), and 14 were written by Wagenmakers. This repository preserves their materials and adds transcriptions and redraws made for this archive. If you use any of it, please cite their paper:
>
> van der Maas, H. L. J., & Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. *The American Journal of Psychology, 118*(1), 29–60. https://doi.org/10.2307/30039042

This repository holds the board positions of the original ACT, as given to 259 players at the 1998 Dutch open championship in Dieren. It contains the original diagrams for all 98 positions used (80 choose-a-move boards as the original GIFs, and 18 recall boards cut from the original recall figure), redraws of every position in high definition (HD), and FEN transcriptions with solutions and recall answers. It is not affiliated with or endorsed by the original authors.

The full task reference, with every item, key, timing and scoring rule, is in [docs/ACT_task_reference.md](docs/ACT_task_reference.md).

## About the ACT

The ACT is a computer test of chess skill with six subtests, taking about one hour. All answers were given with the mouse.

| Order | Subtest | Items | Time per item | Images in this repo |
| --- | --- | --- | --- | --- |
| 1 | Choose-a-move A | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | 40 original GIFs + HD |
| 2 | Motivation questionnaire | 30 | 10 s | none (text only) |
| 3 | Predict-a-move | 42 | 30 s | HD only (no originals exist) |
| 4 | Verbal knowledge | 18 | 15 s | none (text only) |
| 5 | Recall | 18 | 10 s view, 2 s blank, 10 s answer | 18 boards cut from the original figure + the figure + HD |
| 6 | Choose-a-move B | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | 40 original GIFs + HD |

Predict-a-move replays one grandmaster game, Liss vs Hector (Politiken Cup, Copenhagen, 1996), from White's side.

## Repository layout

```
docs/
  ACT_task_reference.md              every item, key, timing and scoring rule, plus the full recovery log
images/
  original/                          the 1998 diagrams (98 boards + 1 figure)
    choose_a_move_A/                 40 GIFs, 258 x 258 px        A01_ej1wb1-b7.gif ... A40_po167wf4-g3.gif
    choose_a_move_B/                 40 GIFs, 258 x 258 px        B01_ej2wc3-e5.gif ... B40_po287wd1-d2.gif
    recall/                          18 PNGs, 256 x 256 px        R01_016nr.png ... R18_r61.png
      recall_all_positions_original_figure.gif   the original 1033 x 1428 px figure they were cut from
  hd/                                redrawn boards, each as SVG and 2000 px PNG
    choose_a_move_A/                 A01_ej1wb1-b7.svg / .png ...
    choose_a_move_B/                 B01_ej2wc3-e5.svg / .png ...
    recall/                          per item: R01_016nr_position, _probe_board, _answer_screen
    predict_a_move/                  per item: P01_item, P01_after_Liss_e4, P01_after_Hector_e5
  screenshot_stopgap/                superseded; kept to document how form A was first recovered
    opgainfo1_full_page.png          full page screenshot of the archived form A item page
    crops/                           21 boards cut from it, 514 x 514 px
data/
  ACT_positions_FEN.csv              item, code, task, FEN, solution (squares and SAN), recall probe and answer, image source
  predict_a_move_positions.csv       item, FEN, Liss's move, Hector's reply
```

File names start with the task letter and item number: A for choose-a-move A, B for choose-a-move B, R for recall, P for predict-a-move. The item number links each image to its row in the CSV files and in the task reference.

* **Choose-a-move codes** give the source (bl Bloch, S Suetin, po Portisch and Sárközy, E Euwe, ej new items by Wagenmakers), the problem number, `w` for White to move, and the solution from square to square. So `A12_bl524wd6-d8` is choose-a-move A item 12, Bloch problem 524, White plays d6 to d8.
* **Recall codes** give the number of pieces (016 = 0 to 16, 1724 = 17 to 24, 2532 = 25 to 32) and the position type, as labelled in the original figure; codes starting with r are random positions.
* **Predict-a-move** file names include the move played, e.g. `P26_after_Liss_Nxh6` (check signs are dropped from file names).

| Original (1998) | HD redraw |
| --- | --- |
| ![Choose-a-move A item 12, original](images/original/choose_a_move_A/A12_bl524wd6-d8.gif) | <img src="images/hd/choose_a_move_A/A12_bl524wd6-d8.svg" width="258" alt="Choose-a-move A item 12, HD redraw"> |

## The items

The tables below list every board item in the ACT, with its source, solution and 1998 results, and link to its images. The motivation and verbal knowledge items, the scoring rules and the subscales are in the [task reference](docs/ACT_task_reference.md).

### Where the choose-a-move positions come from

Number of items from each source, by form and block (tactical / positional / endgame).

| Source | Code | Choose-a-move A | Choose-a-move B | Total |
| --- | --- | --- | --- | --- |
| Bloch (1994), *The art of combination* | bl | 18 / 0 / 0 | 18 / 0 / 0 | 36 |
| Suetin (1976), *Schachstrategie für Fortgeschrittene* | S | 0 / 6 / 0 | 0 / 5 / 0 | 11 |
| Portisch & Sárközy (1986), *Endspiele* | po | 0 / 0 / 7 | 0 / 0 / 8 | 15 |
| Euwe (source not named in the paper) | E | 0 / 2 / 0 | 0 / 2 / 0 | 4 |
| New positions by Wagenmakers | ej | 2 / 2 / 3 | 2 / 3 / 2 | 14 |
| **All** | | 20 / 10 / 10 | 20 / 10 / 10 | 80 |

### Choose-a-move A

White to move; the player had 30 s to find the best move. Accuracy is the proportion of the 1998 players who found it.

<details><summary>Show all 40 items</summary>

| Item | Block | Source | Solution | Accuracy 1998 | Images |
| --- | --- | --- | --- | --- | --- |
| 1 | Tactical | Wagenmakers, no. 1 | b1-b7 (Rxb7+) | .94 | [original](images/original/choose_a_move_A/A01_ej1wb1-b7.gif) · [HD](images/hd/choose_a_move_A/A01_ej1wb1-b7.svg) |
| 2 | Tactical | Wagenmakers, no. 3 | e4-d6 (Nxd6) | .95 | [original](images/original/choose_a_move_A/A02_ej3we4-d6.gif) · [HD](images/hd/choose_a_move_A/A02_ej3we4-d6.svg) |
| 3 | Tactical | Bloch (1994), no. 193 | c4-f7 (Qxf7) | .93 | [original](images/original/choose_a_move_A/A03_bl193wc4-f7.gif) · [HD](images/hd/choose_a_move_A/A03_bl193wc4-f7.svg) |
| 4 | Tactical | Bloch (1994), no. 373 | e1-h1 (Rh1+) | .74 | [original](images/original/choose_a_move_A/A04_bl373we1-h1.gif) · [HD](images/hd/choose_a_move_A/A04_bl373we1-h1.svg) |
| 5 | Tactical | Bloch (1994), no. 805 | g1-g8 (Rg8#) | .90 | [original](images/original/choose_a_move_A/A05_bl805wg1-g8.gif) · [HD](images/hd/choose_a_move_A/A05_bl805wg1-g8.svg) |
| 6 | Tactical | Bloch (1994), no. 14 | e1-e5 (Rxe5) | .71 | [original](images/original/choose_a_move_A/A06_bl14we1-e5.gif) · [HD](images/hd/choose_a_move_A/A06_bl14we1-e5.svg) |
| 7 | Tactical | Bloch (1994), no. 455 | g7-h7 (Rh7+) | .70 | [original](images/original/choose_a_move_A/A07_bl455wg7-h7.gif) · [HD](images/hd/choose_a_move_A/A07_bl455wg7-h7.svg) |
| 8 | Tactical | Bloch (1994), no. 201 | c5-c6 (c6+) | .54 | [original](images/original/choose_a_move_A/A08_bl201wc5-c6.gif) · [HD](images/hd/choose_a_move_A/A08_bl201wc5-c6.svg) |
| 9 | Tactical | Bloch (1994), no. 306 | d4-e4 (Re4) | .50 | [original](images/original/choose_a_move_A/A09_bl306wd4-e4.gif) · [HD](images/hd/choose_a_move_A/A09_bl306wd4-e4.svg) |
| 10 | Tactical | Bloch (1994), no. 807 | d4-h8 (Qh8+) | .38 | [original](images/original/choose_a_move_A/A10_bl807wd4-h8.gif) · [HD](images/hd/choose_a_move_A/A10_bl807wd4-h8.svg) |
| 11 | Tactical | Bloch (1994), no. 25 | f6-f7 (Rf7) | .63 | [original](images/original/choose_a_move_A/A11_bl25wf6-f7.gif) · [HD](images/hd/choose_a_move_A/A11_bl25wf6-f7.svg) |
| 12 | Tactical | Bloch (1994), no. 524 | d6-d8 (Rd8+) | .26 | [original](images/original/choose_a_move_A/A12_bl524wd6-d8.gif) · [HD](images/hd/choose_a_move_A/A12_bl524wd6-d8.svg) |
| 13 | Tactical | Bloch (1994), no. 617 | g3-g7 (Rxg7) | .46 | [original](images/original/choose_a_move_A/A13_bl617wg3-g7.gif) · [HD](images/hd/choose_a_move_A/A13_bl617wg3-g7.svg) |
| 14 | Tactical | Bloch (1994), no. 29 | b7-e7 (Qxe7+) | .35 | [original](images/original/choose_a_move_A/A14_bl29wb7-e7.gif) · [HD](images/hd/choose_a_move_A/A14_bl29wb7-e7.svg) |
| 15 | Tactical | Bloch (1994), no. 237 | h6-h4 (Qh4) | .09 | [original](images/original/choose_a_move_A/A15_bl237wh6-h4.gif) · [HD](images/hd/choose_a_move_A/A15_bl237wh6-h4.svg) |
| 16 | Tactical | Bloch (1994), no. 407 | h5-g6 (Qg6) | .19 | [original](images/original/choose_a_move_A/A16_bl407wh5-g6.gif) · [HD](images/hd/choose_a_move_A/A16_bl407wh5-g6.svg) |
| 17 | Tactical | Bloch (1994), no. 538 | b5-e8 (Be8) | .38 | [original](images/original/choose_a_move_A/A17_bl538wb5-e8.gif) · [HD](images/hd/choose_a_move_A/A17_bl538wb5-e8.svg) |
| 18 | Tactical | Bloch (1994), no. 113 | a2-a6 (Rxa6) | .15 | [original](images/original/choose_a_move_A/A18_bl113wa2-a6.gif) · [HD](images/hd/choose_a_move_A/A18_bl113wa2-a6.svg) |
| 19 | Tactical | Bloch (1994), no. 414 | g5-d2 (Bd2) | .09 | [original](images/original/choose_a_move_A/A19_bl414wg5-d2.gif) · [HD](images/hd/choose_a_move_A/A19_bl414wg5-d2.svg) |
| 20 | Tactical | Bloch (1994), no. 526 | c5-e4 (Ne4) | .22 | [original](images/original/choose_a_move_A/A20_bl526wc5-e4.gif) · [HD](images/hd/choose_a_move_A/A20_bl526wc5-e4.svg) |
| 21 | Positional | Suetin (1976), no. 69 | a2-a4 (a4) | .94 | [original](images/original/choose_a_move_A/A21_S69wa2-a4.gif) · [HD](images/hd/choose_a_move_A/A21_S69wa2-a4.svg) |
| 22 | Positional | Wagenmakers, no. 6 | c1-a3 (Ba3) | .41 | [original](images/original/choose_a_move_A/A22_ej6wc1-a3.gif) · [HD](images/hd/choose_a_move_A/A22_ej6wc1-a3.svg) |
| 23 | Positional | Wagenmakers, no. 2 | b5-c6 (Bxc6) | .74 | [original](images/original/choose_a_move_A/A23_ej2wb5-c6.gif) · [HD](images/hd/choose_a_move_A/A23_ej2wb5-c6.svg) |
| 24 | Positional | Euwe, no. 27 | b2-b4 (b4) | .23 | [original](images/original/choose_a_move_A/A24_E27wb2-b4.gif) · [HD](images/hd/choose_a_move_A/A24_E27wb2-b4.svg) |
| 25 | Positional | Suetin (1976), no. 13 | g2-f1 (Bf1) | .20 | [original](images/original/choose_a_move_A/A25_S13wg2-f1.gif) · [HD](images/hd/choose_a_move_A/A25_S13wg2-f1.svg) |
| 26 | Positional | Suetin (1976), no. 49 | f2-g1 (Bg1) | .15 | [original](images/original/choose_a_move_A/A26_S49wf2-g1.gif) · [HD](images/hd/choose_a_move_A/A26_S49wf2-g1.svg) |
| 27 | Positional | Euwe, no. 45 | d1-d5 (Rd5) | .18 | [original](images/original/choose_a_move_A/A27_E45wd1-d5.gif) · [HD](images/hd/choose_a_move_A/A27_E45wd1-d5.svg) |
| 28 | Positional | Suetin (1976), no. 102 | f3-e4 (Qe4) | .24 | [original](images/original/choose_a_move_A/A28_S102wf3-e4.gif) · [HD](images/hd/choose_a_move_A/A28_S102wf3-e4.svg) |
| 29 | Positional | Suetin (1976), no. 25 | g2-f3 (Bf3) | .06 | [original](images/original/choose_a_move_A/A29_S25wg2-f3.gif) · [HD](images/hd/choose_a_move_A/A29_S25wg2-f3.svg) |
| 30 | Positional | Suetin (1976), no. 261 | e2-e3 (Re3) | .04 | [original](images/original/choose_a_move_A/A30_S261we2-e3.gif) · [HD](images/hd/choose_a_move_A/A30_S261we2-e3.svg) |
| 31 | Endgame | Wagenmakers, no. 5 | c7-c8 (c8=Q+) | .98 | [original](images/original/choose_a_move_A/A31_ej5wc7-c8.gif) · [HD](images/hd/choose_a_move_A/A31_ej5wc7-c8.svg) |
| 32 | Endgame | Wagenmakers, no. 2 | c2-c4 (c4) | .88 | [original](images/original/choose_a_move_A/A32_ej2wc2-c4.gif) · [HD](images/hd/choose_a_move_A/A32_ej2wc2-c4.svg) |
| 33 | Endgame | Wagenmakers, no. 4 | c6-b4 (Nb4) | .89 | [original](images/original/choose_a_move_A/A33_ej4wc6-b4.gif) · [HD](images/hd/choose_a_move_A/A33_ej4wc6-b4.svg) |
| 34 | Endgame | Portisch & Sárközy (1986), no. 171 | d6-e5 (Ke5) | .77 | [original](images/original/choose_a_move_A/A34_po171wd6-e5.gif) · [HD](images/hd/choose_a_move_A/A34_po171wd6-e5.svg) |
| 35 | Endgame | Portisch & Sárközy (1986), no. 55 | a5-a6 (a6) | .53 | [original](images/original/choose_a_move_A/A35_po55wa5-a6.gif) · [HD](images/hd/choose_a_move_A/A35_po55wa5-a6.svg) |
| 36 | Endgame | Portisch & Sárközy (1986), no. 386 | c2-b2 (Rb2) | .15 | [original](images/original/choose_a_move_A/A36_po386wc2-b2.gif) · [HD](images/hd/choose_a_move_A/A36_po386wc2-b2.svg) |
| 37 | Endgame | Portisch & Sárközy (1986), no. 551 | f8-g6 (Ng6) | .18 | [original](images/original/choose_a_move_A/A37_po551wf8-g6.gif) · [HD](images/hd/choose_a_move_A/A37_po551wf8-g6.svg) |
| 38 | Endgame | Portisch & Sárközy (1986), no. 313 | h8-h3 (Rh3) | .39 | [original](images/original/choose_a_move_A/A38_po313wh8-h3.gif) · [HD](images/hd/choose_a_move_A/A38_po313wh8-h3.svg) |
| 39 | Endgame | Portisch & Sárközy (1986), no. 252 | e8-g7 (Ng7) | .23 | [original](images/original/choose_a_move_A/A39_po252we8-g7.gif) · [HD](images/hd/choose_a_move_A/A39_po252we8-g7.svg) |
| 40 | Endgame | Portisch & Sárközy (1986), no. 167 | f4-g3 (Bg3) | .28 | [original](images/original/choose_a_move_A/A40_po167wf4-g3.gif) · [HD](images/hd/choose_a_move_A/A40_po167wf4-g3.svg) |

</details>

### Choose-a-move B

White to move; the player had 30 s to find the best move. Accuracy is the proportion of the 1998 players who found it.

<details><summary>Show all 40 items</summary>

| Item | Block | Source | Solution | Accuracy 1998 | Images |
| --- | --- | --- | --- | --- | --- |
| 1 | Tactical | Wagenmakers, no. 2 | c3-e5 (Bxe5+) | .96 | [original](images/original/choose_a_move_B/B01_ej2wc3-e5.gif) · [HD](images/hd/choose_a_move_B/B01_ej2wc3-e5.svg) |
| 2 | Tactical | Wagenmakers, no. 4 | b6-a7 (bxa7) | .94 | [original](images/original/choose_a_move_B/B02_ej4wb6-a7.gif) · [HD](images/hd/choose_a_move_B/B02_ej4wb6-a7.svg) |
| 3 | Tactical | Bloch (1994), no. 454 | c2-h7 (Qh7#) | .82 | [original](images/original/choose_a_move_B/B03_bl454wc2-h7.gif) · [HD](images/hd/choose_a_move_B/B03_bl454wc2-h7.svg) |
| 4 | Tactical | Bloch (1994), no. 523 | f7-f6 (Qxf6#) | .88 | [original](images/original/choose_a_move_B/B04_bl523wf7-f6.gif) · [HD](images/hd/choose_a_move_B/B04_bl523wf7-f6.svg) |
| 5 | Tactical | Bloch (1994), no. 71 | a7-e7 (Re7+) | .89 | [original](images/original/choose_a_move_B/B05_bl71wa7-e7.gif) · [HD](images/hd/choose_a_move_B/B05_bl71wa7-e7.svg) |
| 6 | Tactical | Bloch (1994), no. 194 | b4-d6 (Bxd6+) | .75 | [original](images/original/choose_a_move_B/B06_bl194wb4-d6.gif) · [HD](images/hd/choose_a_move_B/B06_bl194wb4-d6.svg) |
| 7 | Tactical | Bloch (1994), no. 511 | e4-f6 (Nf6+) | .75 | [original](images/original/choose_a_move_B/B07_bl511we4-f6.gif) · [HD](images/hd/choose_a_move_B/B07_bl511we4-f6.svg) |
| 8 | Tactical | Bloch (1994), no. 375 | h4-h5 (Qxh5+) | .67 | [original](images/original/choose_a_move_B/B08_bl375wh4-h5.gif) · [HD](images/hd/choose_a_move_B/B08_bl375wh4-h5.svg) |
| 9 | Tactical | Bloch (1994), no. 457 | e7-d7 (Rd7+) | .42 | [original](images/original/choose_a_move_B/B09_bl457we7-d7.gif) · [HD](images/hd/choose_a_move_B/B09_bl457we7-d7.svg) |
| 10 | Tactical | Bloch (1994), no. 608 | d5-f6 (Nf6+) | .68 | [original](images/original/choose_a_move_B/B10_bl608wd5-f6.gif) · [HD](images/hd/choose_a_move_B/B10_bl608wd5-f6.svg) |
| 11 | Tactical | Bloch (1994), no. 210 | d3-d8 (Qd8+) | .52 | [original](images/original/choose_a_move_B/B11_bl210wd3-d8.gif) · [HD](images/hd/choose_a_move_B/B11_bl210wd3-d8.svg) |
| 12 | Tactical | Bloch (1994), no. 315 | d2-d5 (Qd5+) | .41 | [original](images/original/choose_a_move_B/B12_bl315wd2-d5.gif) · [HD](images/hd/choose_a_move_B/B12_bl315wd2-d5.svg) |
| 13 | Tactical | Bloch (1994), no. 812 | h1-h8 (Rh8+) | .53 | [original](images/original/choose_a_move_B/B13_bl812wh1-h8.gif) · [HD](images/hd/choose_a_move_B/B13_bl812wh1-h8.svg) |
| 14 | Tactical | Bloch (1994), no. 104 | c7-b7 (Qb7) | .40 | [original](images/original/choose_a_move_B/B14_bl104wc7-b7.gif) · [HD](images/hd/choose_a_move_B/B14_bl104wc7-b7.svg) |
| 15 | Tactical | Bloch (1994), no. 463 | e6-f5 (Qxf5) | .62 | [original](images/original/choose_a_move_B/B15_bl463we6-f5.gif) · [HD](images/hd/choose_a_move_B/B15_bl463we6-f5.svg) |
| 16 | Tactical | Bloch (1994), no. 619 | d3-g6 (Qg6) | .20 | [original](images/original/choose_a_move_B/B16_bl619wd3-g6.gif) · [HD](images/hd/choose_a_move_B/B16_bl619wd3-g6.svg) |
| 17 | Tactical | Bloch (1994), no. 217 | b6-c6 (Rxc6+) | .33 | [original](images/original/choose_a_move_B/B17_bl217wb6-c6.gif) · [HD](images/hd/choose_a_move_B/B17_bl217wb6-c6.svg) |
| 18 | Tactical | Bloch (1994), no. 320 | a7-g7 (Rg7+) | .28 | [original](images/original/choose_a_move_B/B18_bl320wa7-g7.gif) · [HD](images/hd/choose_a_move_B/B18_bl320wa7-g7.svg) |
| 19 | Tactical | Bloch (1994), no. 664 | d4-e6 (Nxe6) | .32 | [original](images/original/choose_a_move_B/B19_bl664wd4-e6.gif) · [HD](images/hd/choose_a_move_B/B19_bl664wd4-e6.svg) |
| 20 | Tactical | Bloch (1994), no. 824 | a2-a4 (a4) | .08 | [original](images/original/choose_a_move_B/B20_bl824wa2-a4.gif) · [HD](images/hd/choose_a_move_B/B20_bl824wa2-a4.svg) |
| 21 | Positional | Wagenmakers, no. 5 | g5-f6 (Bxf6) | .91 | [original](images/original/choose_a_move_B/B21_ej5wg5-f6.gif) · [HD](images/hd/choose_a_move_B/B21_ej5wg5-f6.svg) |
| 22 | Positional | Wagenmakers, no. 7 | d4-d5 (d5) | .75 | [original](images/original/choose_a_move_B/B22_ej7wd4-d5.gif) · [HD](images/hd/choose_a_move_B/B22_ej7wd4-d5.svg) |
| 23 | Positional | Euwe, no. 5 | f1-e1 (Re1+) | .71 | [original](images/original/choose_a_move_B/B23_E5wf1-e1.gif) · [HD](images/hd/choose_a_move_B/B23_E5wf1-e1.svg) |
| 24 | Positional | Euwe, no. 2 | a1-d1 (Rad1) | .20 | [original](images/original/choose_a_move_B/B24_E2wa1-d1.gif) · [HD](images/hd/choose_a_move_B/B24_E2wa1-d1.svg) |
| 25 | Positional | Wagenmakers, no. 3 | a4-d7 (Bxd7) | .68 | [original](images/original/choose_a_move_B/B25_ej3wa4-d7.gif) · [HD](images/hd/choose_a_move_B/B25_ej3wa4-d7.svg) |
| 26 | Positional | Suetin (1976), no. 172 | h2-h4 (h4) | .19 | [original](images/original/choose_a_move_B/B26_S172wh2-h4.gif) · [HD](images/hd/choose_a_move_B/B26_S172wh2-h4.svg) |
| 27 | Positional | Suetin (1976), no. 156 | a4-a5 (a5) | .08 | [original](images/original/choose_a_move_B/B27_S156wa4-a5.gif) · [HD](images/hd/choose_a_move_B/B27_S156wa4-a5.svg) |
| 28 | Positional | Suetin (1976), no. 237 | b1-b4 (Qb4) | .23 | [original](images/original/choose_a_move_B/B28_S237wb1-b4.gif) · [HD](images/hd/choose_a_move_B/B28_S237wb1-b4.svg) |
| 29 | Positional | Suetin (1976), no. 162 | c4-c5 (c5) | .38 | [original](images/original/choose_a_move_B/B29_S162wc4-c5.gif) · [HD](images/hd/choose_a_move_B/B29_S162wc4-c5.svg) |
| 30 | Positional | Suetin (1976), no. 165 | c4-c5 (c5) | .12 | [original](images/original/choose_a_move_B/B30_S165wc4-c5.gif) · [HD](images/hd/choose_a_move_B/B30_S165wc4-c5.svg) |
| 31 | Endgame | Wagenmakers, no. 6 | d7-d8 (Rd8#) | .98 | [original](images/original/choose_a_move_B/B31_ej6wd7-d8.gif) · [HD](images/hd/choose_a_move_B/B31_ej6wd7-d8.svg) |
| 32 | Endgame | Wagenmakers, no. 3 | e3-a3 (Ra3) | .94 | [original](images/original/choose_a_move_B/B32_ej3we3-a3.gif) · [HD](images/hd/choose_a_move_B/B32_ej3we3-a3.svg) |
| 33 | Endgame | Portisch & Sárközy (1986), no. 22 | h3-h2 (Kh2) | .83 | [original](images/original/choose_a_move_B/B33_po22wh3-h2.gif) · [HD](images/hd/choose_a_move_B/B33_po22wh3-h2.svg) |
| 34 | Endgame | Portisch & Sárközy (1986), no. 280 | f6-f5 (Kf5) | .26 | [original](images/original/choose_a_move_B/B34_po280wf6-f5.gif) · [HD](images/hd/choose_a_move_B/B34_po280wf6-f5.svg) |
| 35 | Endgame | Portisch & Sárközy (1986), no. 8 | e4-e5 (e5) | .38 | [original](images/original/choose_a_move_B/B35_po8we4-e5.gif) · [HD](images/hd/choose_a_move_B/B35_po8we4-e5.svg) |
| 36 | Endgame | Portisch & Sárközy (1986), no. 172 | c4-d5 (cxd5) | .37 | [original](images/original/choose_a_move_B/B36_po172wc4-d5.gif) · [HD](images/hd/choose_a_move_B/B36_po172wc4-d5.svg) |
| 37 | Endgame | Portisch & Sárközy (1986), no. 13 | g2-h1 (Kh1) | .09 | [original](images/original/choose_a_move_B/B37_po13wg2-h1.gif) · [HD](images/hd/choose_a_move_B/B37_po13wg2-h1.svg) |
| 38 | Endgame | Portisch & Sárközy (1986), no. 187 | h3-g2 (Bg2) | .17 | [original](images/original/choose_a_move_B/B38_po187wh3-g2.gif) · [HD](images/hd/choose_a_move_B/B38_po187wh3-g2.svg) |
| 39 | Endgame | Portisch & Sárközy (1986), no. 12 | c2-b1 (Kb1) | .27 | [original](images/original/choose_a_move_B/B39_po12wc2-b1.gif) · [HD](images/hd/choose_a_move_B/B39_po12wc2-b1.svg) |
| 40 | Endgame | Portisch & Sárközy (1986), no. 287 | d1-d2 (Kd2) | .19 | [original](images/original/choose_a_move_B/B40_po287wd1-d2.gif) · [HD](images/hd/choose_a_move_B/B40_po287wd1-d2.svg) |

</details>

### Recall

Each position was shown for 10 s, then one square was marked on an empty board and the player said what had stood there.

<details><summary>Show all 18 items</summary>

| Item | Position code | Probe square | Correct answer | p correct 1998 | Images |
| --- | --- | --- | --- | --- | --- |
| 1 | 016nr | d7 | Empty | .58 | [original](images/original/recall/R01_016nr.png) · [position](images/hd/recall/R01_016nr_position.svg) · [probe](images/hd/recall/R01_016nr_probe_board.svg) · [answer screen](images/hd/recall/R01_016nr_answer_screen.svg) |
| 2 | 016lfnr | h3 | White bishop | .30 | [original](images/original/recall/R02_016lfnr.png) · [position](images/hd/recall/R02_016lfnr_position.svg) · [probe](images/hd/recall/R02_016lfnr_probe_board.svg) · [answer screen](images/hd/recall/R02_016lfnr_answer_screen.svg) |
| 3 | cent2 | d6 | Empty | .74 | [original](images/original/recall/R03_cent2.png) · [position](images/hd/recall/R03_cent2_position.svg) · [probe](images/hd/recall/R03_cent2_probe_board.svg) · [answer screen](images/hd/recall/R03_cent2_answer_screen.svg) |
| 4 | r11 | g7 | Black pawn | .55 | [original](images/original/recall/R04_r11.png) · [position](images/hd/recall/R04_r11_position.svg) · [probe](images/hd/recall/R04_r11_probe_board.svg) · [answer screen](images/hd/recall/R04_r11_answer_screen.svg) |
| 5 | 016lfr | e8 | Black bishop | .28 | [original](images/original/recall/R05_016lfr.png) · [position](images/hd/recall/R05_016lfr_position.svg) · [probe](images/hd/recall/R05_016lfr_probe_board.svg) · [answer screen](images/hd/recall/R05_016lfr_answer_screen.svg) |
| 6 | 1724nr | h3 | White pawn | .75 | [original](images/original/recall/R06_1724nr.png) · [position](images/hd/recall/R06_1724nr_position.svg) · [probe](images/hd/recall/R06_1724nr_probe_board.svg) · [answer screen](images/hd/recall/R06_1724nr_answer_screen.svg) |
| 7 | gr15 | c8 | Black rook | .69 | [original](images/original/recall/R07_gr15.png) · [position](images/hd/recall/R07_gr15_position.svg) · [probe](images/hd/recall/R07_gr15_probe_board.svg) · [answer screen](images/hd/recall/R07_gr15_answer_screen.svg) |
| 8 | r21 | h3 | White pawn | .78 | [original](images/original/recall/R08_r21.png) · [position](images/hd/recall/R08_r21_position.svg) · [probe](images/hd/recall/R08_r21_probe_board.svg) · [answer screen](images/hd/recall/R08_r21_answer_screen.svg) |
| 9 | r31 | g6 | White king | .16 | [original](images/original/recall/R09_r31.png) · [position](images/hd/recall/R09_r31_position.svg) · [probe](images/hd/recall/R09_r31_probe_board.svg) · [answer screen](images/hd/recall/R09_r31_answer_screen.svg) |
| 10 | 1724r | c4 | White pawn | .43 | [original](images/original/recall/R10_1724r.png) · [position](images/hd/recall/R10_1724r_position.svg) · [probe](images/hd/recall/R10_1724r_probe_board.svg) · [answer screen](images/hd/recall/R10_1724r_answer_screen.svg) |
| 11 | 1724lf | b1 | White rook | .68 | [original](images/original/recall/R11_1724lf.png) · [position](images/hd/recall/R11_1724lf_position.svg) · [probe](images/hd/recall/R11_1724lf_probe_board.svg) · [answer screen](images/hd/recall/R11_1724lf_answer_screen.svg) |
| 12 | 2532r | e4 | Black queen | .50 | [original](images/original/recall/R12_2532r.png) · [position](images/hd/recall/R12_2532r_position.svg) · [probe](images/hd/recall/R12_2532r_probe_board.svg) · [answer screen](images/hd/recall/R12_2532r_answer_screen.svg) |
| 13 | r41 | b7 | Black king | .50 | [original](images/original/recall/R13_r41.png) · [position](images/hd/recall/R13_r41_position.svg) · [probe](images/hd/recall/R13_r41_probe_board.svg) · [answer screen](images/hd/recall/R13_r41_answer_screen.svg) |
| 14 | gr10 | a5 | Black queen | .58 | [original](images/original/recall/R14_gr10.png) · [position](images/hd/recall/R14_gr10_position.svg) · [probe](images/hd/recall/R14_gr10_probe_board.svg) · [answer screen](images/hd/recall/R14_gr10_answer_screen.svg) |
| 15 | ninoa | c3 | White knight | .85 | [original](images/original/recall/R15_ninoa.png) · [position](images/hd/recall/R15_ninoa_position.svg) · [probe](images/hd/recall/R15_ninoa_probe_board.svg) · [answer screen](images/hd/recall/R15_ninoa_answer_screen.svg) |
| 16 | r51 | g2 | Empty | .30 | [original](images/original/recall/R16_r51.png) · [position](images/hd/recall/R16_r51_position.svg) · [probe](images/hd/recall/R16_r51_probe_board.svg) · [answer screen](images/hd/recall/R16_r51_answer_screen.svg) |
| 17 | pc54 | g6 | Black knight | .62 | [original](images/original/recall/R17_pc54.png) · [position](images/hd/recall/R17_pc54_position.svg) · [probe](images/hd/recall/R17_pc54_probe_board.svg) · [answer screen](images/hd/recall/R17_pc54_answer_screen.svg) |
| 18 | r61 | g2 | Empty | .31 | [original](images/original/recall/R18_r61.png) · [position](images/hd/recall/R18_r61_position.svg) · [probe](images/hd/recall/R18_r61_probe_board.svg) · [answer screen](images/hd/recall/R18_r61_answer_screen.svg) |

</details>

### Predict-a-move

Liss vs Hector, replayed from White's side: the player predicted each of Liss's 42 moves. Several moves could earn points; the full scoring list is in the [task reference](docs/ACT_task_reference.md#3-predict-a-move).

<details><summary>Show all 42 items</summary>

| Item | Phase | Liss played | Hector replied | Max points | Boards (HD) |
| --- | --- | --- | --- | --- | --- |
| 1 | Opening | e4 | e5 | 1 | [item](images/hd/predict_a_move/P01_item.svg) · [after Liss](images/hd/predict_a_move/P01_after_Liss_e4.svg) · [after Hector](images/hd/predict_a_move/P01_after_Hector_e5.svg) |
| 2 | Opening | Nf3 | Nc6 | 1 | [item](images/hd/predict_a_move/P02_item.svg) · [after Liss](images/hd/predict_a_move/P02_after_Liss_Nf3.svg) · [after Hector](images/hd/predict_a_move/P02_after_Hector_Nc6.svg) |
| 3 | Opening | Bb5 | a6 | 1 | [item](images/hd/predict_a_move/P03_item.svg) · [after Liss](images/hd/predict_a_move/P03_after_Liss_Bb5.svg) · [after Hector](images/hd/predict_a_move/P03_after_Hector_a6.svg) |
| 4 | Opening | Ba4 | Nf6 | 1 | [item](images/hd/predict_a_move/P04_item.svg) · [after Liss](images/hd/predict_a_move/P04_after_Liss_Ba4.svg) · [after Hector](images/hd/predict_a_move/P04_after_Hector_Nf6.svg) |
| 5 | Opening | O-O | Be7 | 2 | [item](images/hd/predict_a_move/P05_item.svg) · [after Liss](images/hd/predict_a_move/P05_after_Liss_O-O.svg) · [after Hector](images/hd/predict_a_move/P05_after_Hector_Be7.svg) |
| 6 | Opening | Re1 | b5 | 2 | [item](images/hd/predict_a_move/P06_item.svg) · [after Liss](images/hd/predict_a_move/P06_after_Liss_Re1.svg) · [after Hector](images/hd/predict_a_move/P06_after_Hector_b5.svg) |
| 7 | Opening | Bb3 | Bb7 | 1 | [item](images/hd/predict_a_move/P07_item.svg) · [after Liss](images/hd/predict_a_move/P07_after_Liss_Bb3.svg) · [after Hector](images/hd/predict_a_move/P07_after_Hector_Bb7.svg) |
| 8 | Opening | c3 | d5 | 2 | [item](images/hd/predict_a_move/P08_item.svg) · [after Liss](images/hd/predict_a_move/P08_after_Liss_c3.svg) · [after Hector](images/hd/predict_a_move/P08_after_Hector_d5.svg) |
| 9 | Opening | exd5 | Nxd5 | 2 | [item](images/hd/predict_a_move/P09_item.svg) · [after Liss](images/hd/predict_a_move/P09_after_Liss_exd5.svg) · [after Hector](images/hd/predict_a_move/P09_after_Hector_Nxd5.svg) |
| 10 | Opening | d4 | exd4 | 2 | [item](images/hd/predict_a_move/P10_item.svg) · [after Liss](images/hd/predict_a_move/P10_after_Liss_d4.svg) · [after Hector](images/hd/predict_a_move/P10_after_Hector_exd4.svg) |
| 11 | Opening | cxd4 | O-O | 2 | [item](images/hd/predict_a_move/P11_item.svg) · [after Liss](images/hd/predict_a_move/P11_after_Liss_cxd4.svg) · [after Hector](images/hd/predict_a_move/P11_after_Hector_O-O.svg) |
| 12 | Opening | Nc3 | Ncb4 | 2 | [item](images/hd/predict_a_move/P12_item.svg) · [after Liss](images/hd/predict_a_move/P12_after_Liss_Nc3.svg) · [after Hector](images/hd/predict_a_move/P12_after_Hector_Ncb4.svg) |
| 13 | Middlegame | a4 | bxa4 | 3 | [item](images/hd/predict_a_move/P13_item.svg) · [after Liss](images/hd/predict_a_move/P13_after_Liss_a4.svg) · [after Hector](images/hd/predict_a_move/P13_after_Hector_bxa4.svg) |
| 14 | Middlegame | Rxa4 | Qd6 | 2 | [item](images/hd/predict_a_move/P14_item.svg) · [after Liss](images/hd/predict_a_move/P14_after_Liss_Rxa4.svg) · [after Hector](images/hd/predict_a_move/P14_after_Hector_Qd6.svg) |
| 15 | Middlegame | Ne5 | Rad8 | 3 | [item](images/hd/predict_a_move/P15_item.svg) · [after Liss](images/hd/predict_a_move/P15_after_Liss_Ne5.svg) · [after Hector](images/hd/predict_a_move/P15_after_Hector_Rad8.svg) |
| 16 | Middlegame | Qh5 | Qb6 | 4 | [item](images/hd/predict_a_move/P16_item.svg) · [after Liss](images/hd/predict_a_move/P16_after_Liss_Qh5.svg) · [after Hector](images/hd/predict_a_move/P16_after_Hector_Qb6.svg) |
| 17 | Middlegame | Be3 | c5 | 4 | [item](images/hd/predict_a_move/P17_item.svg) · [after Liss](images/hd/predict_a_move/P17_after_Liss_Be3.svg) · [after Hector](images/hd/predict_a_move/P17_after_Hector_c5.svg) |
| 18 | Middlegame | dxc5 | Bxc5 | 2 | [item](images/hd/predict_a_move/P18_item.svg) · [after Liss](images/hd/predict_a_move/P18_after_Liss_dxc5.svg) · [after Hector](images/hd/predict_a_move/P18_after_Hector_Bxc5.svg) |
| 19 | Middlegame | Bxc5 | Qxc5 | 1 | [item](images/hd/predict_a_move/P19_item.svg) · [after Liss](images/hd/predict_a_move/P19_after_Liss_Bxc5.svg) · [after Hector](images/hd/predict_a_move/P19_after_Hector_Qxc5.svg) |
| 20 | Middlegame | Ne4 | Qb6 | 4 | [item](images/hd/predict_a_move/P20_item.svg) · [after Liss](images/hd/predict_a_move/P20_after_Liss_Ne4.svg) · [after Hector](images/hd/predict_a_move/P20_after_Hector_Qb6.svg) |
| 21 | Middlegame | Ng5 | h6 | 2 | [item](images/hd/predict_a_move/P21_item.svg) · [after Liss](images/hd/predict_a_move/P21_after_Liss_Ng5.svg) · [after Hector](images/hd/predict_a_move/P21_after_Hector_h6.svg) |
| 22 | Middlegame | Ngxf7 | Rd6 | 2 | [item](images/hd/predict_a_move/P22_item.svg) · [after Liss](images/hd/predict_a_move/P22_after_Liss_Ngxf7.svg) · [after Hector](images/hd/predict_a_move/P22_after_Hector_Rd6.svg) |
| 23 | Middlegame | Nc4 | Re6 | 4 | [item](images/hd/predict_a_move/P23_item.svg) · [after Liss](images/hd/predict_a_move/P23_after_Liss_Nc4.svg) · [after Hector](images/hd/predict_a_move/P23_after_Hector_Re6.svg) |
| 24 | Middlegame | Rf1 | Qd4 | 2 | [item](images/hd/predict_a_move/P24_item.svg) · [after Liss](images/hd/predict_a_move/P24_after_Liss_Rf1.svg) · [after Hector](images/hd/predict_a_move/P24_after_Hector_Qd4.svg) |
| 25 | Middlegame | Ncd6 | Nf4 | 3 | [item](images/hd/predict_a_move/P25_item.svg) · [after Liss](images/hd/predict_a_move/P25_after_Liss_Ncd6.svg) · [after Hector](images/hd/predict_a_move/P25_after_Hector_Nf4.svg) |
| 26 | Middlegame | Nxh6+ | Kh7 | 5 | [item](images/hd/predict_a_move/P26_item.svg) · [after Liss](images/hd/predict_a_move/P26_after_Liss_Nxh6.svg) · [after Hector](images/hd/predict_a_move/P26_after_Hector_Kh7.svg) |
| 27 | Middlegame | Nhf5+ | Nxh5 | 2 | [item](images/hd/predict_a_move/P27_item.svg) · [after Liss](images/hd/predict_a_move/P27_after_Liss_Nhf5.svg) · [after Hector](images/hd/predict_a_move/P27_after_Hector_Nxh5.svg) |
| 28 | Middlegame | Nxd4 | Rxd6 | 1 | [item](images/hd/predict_a_move/P28_item.svg) · [after Liss](images/hd/predict_a_move/P28_after_Liss_Nxd4.svg) · [after Hector](images/hd/predict_a_move/P28_after_Hector_Rxd6.svg) |
| 29 | Middlegame | Rxb4 | Ba8 | 1 | [item](images/hd/predict_a_move/P29_item.svg) · [after Liss](images/hd/predict_a_move/P29_after_Liss_Rxb4.svg) · [after Hector](images/hd/predict_a_move/P29_after_Hector_Ba8.svg) |
| 30 | Endgame | Ne6 | Rf6 | 3 | [item](images/hd/predict_a_move/P30_item.svg) · [after Liss](images/hd/predict_a_move/P30_after_Liss_Ne6.svg) · [after Hector](images/hd/predict_a_move/P30_after_Hector_Rf6.svg) |
| 31 | Endgame | Rh4 | g6 | 3 | [item](images/hd/predict_a_move/P31_item.svg) · [after Liss](images/hd/predict_a_move/P31_after_Liss_Rh4.svg) · [after Hector](images/hd/predict_a_move/P31_after_Hector_g6.svg) |
| 32 | Endgame | g4 | Rb6 | 2 | [item](images/hd/predict_a_move/P32_item.svg) · [after Liss](images/hd/predict_a_move/P32_after_Liss_g4.svg) · [after Hector](images/hd/predict_a_move/P32_after_Hector_Rb6.svg) |
| 33 | Endgame | Bc4 | Rbxe6 | 2 | [item](images/hd/predict_a_move/P33_item.svg) · [after Liss](images/hd/predict_a_move/P33_after_Liss_Bc4.svg) · [after Hector](images/hd/predict_a_move/P33_after_Hector_Rbxe6.svg) |
| 34 | Endgame | Bxe6 | Rxe6 | 1 | [item](images/hd/predict_a_move/P34_item.svg) · [after Liss](images/hd/predict_a_move/P34_after_Liss_Bxe6.svg) · [after Hector](images/hd/predict_a_move/P34_after_Hector_Rxe6.svg) |
| 35 | Endgame | gxh5 | g5 | 2 | [item](images/hd/predict_a_move/P35_item.svg) · [after Liss](images/hd/predict_a_move/P35_after_Liss_gxh5.svg) · [after Hector](images/hd/predict_a_move/P35_after_Hector_g5.svg) |
| 36 | Endgame | Rg4 | Kh6 | 2 | [item](images/hd/predict_a_move/P36_item.svg) · [after Liss](images/hd/predict_a_move/P36_after_Liss_Rg4.svg) · [after Hector](images/hd/predict_a_move/P36_after_Hector_Kh6.svg) |
| 37 | Endgame | f4 | Kxh5 | 3 | [item](images/hd/predict_a_move/P37_item.svg) · [after Liss](images/hd/predict_a_move/P37_after_Liss_f4.svg) · [after Hector](images/hd/predict_a_move/P37_after_Hector_Kxh5.svg) |
| 38 | Endgame | Rxg5+ | Kh4 | 1 | [item](images/hd/predict_a_move/P38_item.svg) · [after Liss](images/hd/predict_a_move/P38_after_Liss_Rxg5.svg) · [after Hector](images/hd/predict_a_move/P38_after_Hector_Kh4.svg) |
| 39 | Endgame | Rg8 | Bb7 | 3 | [item](images/hd/predict_a_move/P39_item.svg) · [after Liss](images/hd/predict_a_move/P39_after_Liss_Rg8.svg) · [after Hector](images/hd/predict_a_move/P39_after_Hector_Bb7.svg) |
| 40 | Endgame | f5 | Rf6 | 2 | [item](images/hd/predict_a_move/P40_item.svg) · [after Liss](images/hd/predict_a_move/P40_after_Liss_f5.svg) · [after Hector](images/hd/predict_a_move/P40_after_Hector_Rf6.svg) |
| 41 | Endgame | Rg6 | Rf8 | 2 | [item](images/hd/predict_a_move/P41_item.svg) · [after Liss](images/hd/predict_a_move/P41_after_Liss_Rg6.svg) · [after Hector](images/hd/predict_a_move/P41_after_Hector_Rf8.svg) |
| 42 | Endgame | f6 | (Black resigns) | 2 | [item](images/hd/predict_a_move/P42_item.svg) · [after Liss](images/hd/predict_a_move/P42_after_Liss_f6.svg) |

</details>

## How the original images were recovered

The ACT's web pages went offline years ago, and the test's diagrams were never published in one place. They were recovered in six steps.

1. **The LNIRT R package.** The starting point was the `AmsterdamChess` data set in the [LNIRT](https://CRAN.R-project.org/package=LNIRT) package on CRAN, which holds Elo ratings, accuracy and response times on 40 items for the 259 players. These answers match choose-a-move A in the 1998 data file exactly (10,240 of 10,240). The data set has no positions, but its documentation cites the 2005 paper, which led to the authors' own pages.
2. **The authors' pages.** Van der Maas hosted the ACT on two University of Amsterdam sites, an older one (`users.fmg.uva.nl/hvandermaas/chesshtml/`) and his Chess Psychology page (`hvandermaas.socsci.uva.nl`). Both survive only as Wayback Machine captures, the newer from April 2019. A crawl of those captures on 18 Nov 2026 recovered the recall figure, the full 1998 data file (`opennkweb.sav`) and 19 of the 40 choose-a-move A diagrams; the item pages, with their solutions and keys, were saved from the same captures.
3. **Choose-a-move B.** All 40 diagrams were recovered from a saved web archive copy of the archived form B item page.
4. **The other 21 choose-a-move A diagrams.** The saved form A page kept none of its images, so the 21 missing boards were first cut from a full page screenshot (`images/screenshot_stopgap/`). The Wayback Machine's file index (CDX API) then showed that every image in the page's folder had been captured in April 2019, though the normal search pages did not list them. On 30 Nov 2026 the 21 GIFs were fetched in their raw form and compared pixel by pixel with the screenshot crops: all 21 show the same position.
5. **Recall.** The 18 recall positions survive as one composite figure, which was cut into 18 boards.
6. **Predict-a-move.** A full listing of both sites in the file index confirmed that no images of these positions were ever published, since the web page drew its board with a script. The 42 positions were redrawn from the game score.

| Set | Items | Source | Recovered | Format |
| --- | --- | --- | --- | --- |
| Choose-a-move A | 13, 15 to 25, 27 to 30, 35 to 37 (19 items) | Crawl of the archived pages | 18 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move A | 1 to 12, 14, 26, 31 to 34, 38 to 40 (21 items) | Raw captures of 26 Apr 2019, found through the file index | 30 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move B | all 40 | Saved web archive copy of the form B item page | 30 Nov 2026 | GIF, 258 x 258 px |
| Recall | all 18 | Composite figure (`recall_files/image003.gif`), saved here as `recall_all_positions_original_figure.gif` | 18 Nov 2026 | GIF figure, 1033 x 1428 px; boards saved as 256 px PNG |

The exact Wayback Machine addresses and the full list of files on both sites are in the [archive log](docs/ACT_task_reference.md#recovering-the-original-diagrams-archive-log) of the task reference.

## Transcription and checks

Pieces were read from each original image (yellow pieces are White, grey are Black) and converted to FEN, then checked by eye on a sample of boards. In addition:

* every choose-a-move solution is a legal move for White in its transcribed position (80 of 80);
* every board has exactly one king per side, and no side not to move is in check;
* every recall probe square holds the answer given in the original `recall.htm` (18 of 18);
* every scoring key agrees with the 1998 data file (`opennkweb.sav`).

Item A31 (c7 to c8) is a pawn promotion and the item code does not name the piece; a queen is assumed.

## About the HD redraws

The HD images keep the ACT's light and dark blue squares and add board coordinates.

* **Recall** items have three images: the position, the blank answer board with the probe square marked by a black circle, and the full answer screen. No original answer screen survives. The layout used here (12 piece types to the right of the board, black row above white, each ordered king, queen, rook, bishop, knight, pawn, with an Empty square below) is a reconstruction consistent with the paper's description.
* **Predict-a-move** has three images per item: the position shown to the player, the board after Liss's move and the board after Hector's reply. Item 42 has no reply board because Black resigned.

## Credit and citation

### The test

The Amsterdam Chess Test is the work of **Han L. J. van der Maas** and **Eric-Jan Wagenmakers** (University of Amsterdam). Cite their paper, given at the top of this page, whenever you use, adapt or report on this material. In BibTeX:

```bibtex
@article{vandermaas2005psychometric,
  author  = {van der Maas, Han L. J. and Wagenmakers, Eric-Jan},
  title   = {A psychometric analysis of chess expertise},
  journal = {The American Journal of Psychology},
  year    = {2005},
  volume  = {118},
  number  = {1},
  pages   = {29--60},
  doi     = {10.2307/30039042}
}
```

### The positions

The ACT authors took most choose-a-move positions from published problem collections. The items coded ej are new positions written by Wagenmakers. The books below are those named in the paper's reference list.

* Bloch, M. (1994). *The art of combination.* London: International Chess Enterprises. (codes bl)
* Suetin, A. (1976). *Schachstrategie für Fortgeschrittene* (Vols. 1 and 2). Berlin: Sportverlag. (codes S)
* Portisch, L., & Sárközy, B. (1986). *Endspiele.* Thun, Switzerland: Harri Deutsch. (codes po)
* Euwe (codes E): the paper names no Euwe source, so these items are identified only by their codes.

Predict-a-move uses the game Eran Liss vs Jonny Hector, Politiken Cup (18th Copenhagen Open), round 5, 1996, 1-0.

### Software and data used

**LNIRT.** Its `AmsterdamChess` data set, which redistributes the 1998 choose-a-move A data of van der Maas and Wagenmakers, was the starting point for the recovery. The package has no citation file of its own; its description asks users to cite the paper on its predecessor, cirt. Cite both:

* Fox, J.-P., Klotzke, K., & Klein Entink, R. (2021). *LNIRT: LogNormal response time item response theory models* (R package version 0.5.1) [Computer software]. https://CRAN.R-project.org/package=LNIRT
* Fox, J.-P., Klein Entink, R., & van der Linden, W. J. (2007). Modeling of responses and response times with the package cirt. *Journal of Statistical Software, 20*(7), 1–14. https://doi.org/10.18637/jss.v020.i07

**Wayback Machine.** The original pages and images survive only in the Internet Archive's captures of van der Maas's University of Amsterdam sites.

* Internet Archive. (n.d.). *Wayback Machine.* Captures of `users.fmg.uva.nl/hvandermaas/chesshtml/` and `hvandermaas.socsci.uva.nl/Homepage_Han_van_der_Maas/Chess_Psychology_files/` (2005 to 2019). Retrieved 18 to 30 November 2026, from https://web.archive.org/

**Drawing and checking the boards.** python-chess was used to check the transcriptions and draw the HD images as SVG; CairoSVG converted them to PNG.

* Fiekas, N. (2025). *python-chess* (Version 1.11.2) [Computer software]. https://github.com/niklasf/python-chess
* Kozea. (n.d.). *CairoSVG* [Computer software]. https://cairosvg.org/

```bibtex
@manual{fox2021lnirt,
  author = {Fox, Jean-Paul and Klotzke, Konrad and Klein Entink, Rinke},
  title  = {{LNIRT}: LogNormal Response Time Item Response Theory Models},
  year   = {2021},
  note   = {R package version 0.5.1},
  url    = {https://CRAN.R-project.org/package=LNIRT}
}

@article{fox2007cirt,
  author  = {Fox, Jean-Paul and Klein Entink, Rinke and van der Linden, Wim J.},
  title   = {Modeling of Responses and Response Times with the Package {cirt}},
  journal = {Journal of Statistical Software},
  year    = {2007},
  volume  = {20},
  number  = {7},
  pages   = {1--14},
  doi     = {10.18637/jss.v020.i07}
}

@software{fiekas2025pythonchess,
  author  = {Fiekas, Niklas},
  title   = {python-chess},
  version = {1.11.2},
  year    = {2025},
  url     = {https://github.com/niklasf/python-chess}
}
```

### Citing this archive

The recovery, FEN transcriptions, checks and HD redraws were done by Declan Grindrod (University of Melbourne, ORCID [0009-0005-4255-9800](https://orcid.org/0009-0005-4255-9800)). If you use them, please cite this archive as well as the original paper:

Grindrod, D. (2026). *Amsterdam Chess Test (ACT) archive: Original diagrams, FEN transcriptions and HD redraws* (Version 1.0) [Data set]. GitHub. https://github.com/declangrindrod/amsterdam-chess-test-archive

```bibtex
@misc{grindrod2026actarchive,
  author       = {Grindrod, Declan},
  orcid        = {0009-0005-4255-9800},
  title        = {Amsterdam Chess Test ({ACT}) archive: Original diagrams, {FEN} transcriptions and {HD} redraws},
  year         = {2026},
  version      = {1.0},
  howpublished = {GitHub},
  url          = {https://github.com/declangrindrod/amsterdam-chess-test-archive},
  note         = {Data set}
}
```

GitHub's "Cite this repository" button gives this citation, from [`CITATION.cff`](CITATION.cff), which also lists the original paper as a reference.

## Rights

The original diagrams and test materials belong to van der Maas and Wagenmakers and are kept here for research use only. They are not covered by any licence granted by this repository. For any other use, please contact the original authors.
