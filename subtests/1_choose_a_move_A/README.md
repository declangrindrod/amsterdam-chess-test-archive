# 1. Choose-a-move A

*Part of the [Amsterdam Chess Test archive](../../README.md). The test and its items are the work of van der Maas and Wagenmakers (2005); see [credit and citation](../../README.md#credit-and-citation).*

[Overview](../../README.md) · [2. Motivation questionnaire →](../2_motivation/README.md)

**Task.** Each item is a chess diagram with White to move. The player drags the best move for White within 30 s; a clock under the board shows the time left. Every item was chosen so that one move is clearly better than all others. After each answer the screen shows the response time and the move registered for 2 s, then the next item. No feedback on correctness is given.

### Instructions

The only surviving copy of the choose-a-move instructions is on slide 10 of a 2004 talk by Han van der Maas ([original slides](../../archive/original_site/README.md)), shown beside the test screen with item A18 on it. The English is from the archive's unofficial translation.

| Dutch (original) | English |
| --- | --- |
| In deze test moet u de beste zet voor wit vinden binnen 30 seconden | In this test you must find the best move for White within 30 seconds |
| Er is altijd maar één beste zet | There is always only one best move |
| Antwoord door met de muis de zet uit te voeren. Klik op het stuk, hou de muis ingeklikt en laat het los op het gewenste veld. Let op: het stuk beweegt niet mee ! | Answer by making the move with the mouse. Click on the piece, keep the mouse button held down and release it on the desired square. Note: the piece does not move along with the mouse! |
| Pas na afloop krijgt u uw score te zien | You only see your score afterwards |
| Uw score hangt af van uw snelheid | Your score depends on your speed |
| U krijgt eerst 2 eenvoudige voorbeelden | You first get 2 simple examples |
| De test bestaat uit 30 opgaven | The test consists of 30 items |
| Let op uw tijd, u heeft maximaal 30 seconden | Watch your time, you have a maximum of 30 seconds |

The slide gives 30 items and 2 examples; the item files, the data and the paper have 40 items per form, and the paper mentions 3 practice items. The slide probably shows an earlier or online version of the instructions.

<img src="../../archive/original_site/slides/slide10_instructions.png" width="480" alt="Slide 10 of the 2004 talk: the instructions beside the test screen">

Slide 14 of the same talk shows every move chosen on item A18 in 1998; the full figures are in [data/responses_1998/choose_a_move_choices.csv](../../data/responses_1998/choose_a_move_choices.csv).

**Structure.** 40 items in three blocks: 20 tactical, 10 positional, 10 endgame, with difficulty rising within each block. Three easy practice items came first to teach the format.

**Scoring.** 1 point for the solution move; 0 for any other move, an illegal move or no move within 30 s. Total 0 to 40, with subscores for tactical (items 1 to 20), positional (21 to 30) and endgame (31 to 40). A speed weighted score (CISRT) was also computed; see [scoring](../../docs/scoring.md).

**Items.** The code gives the source, its problem number, "w" for White to move, and the solution from square to square. Positions are diagram images in the archived item file (opgainfo.htm); their FENs are in [data/choose_a_move_items.csv](../../data/choose_a_move_items.csv). Every solution matches the move scored 1 in the 1998 data. Accuracy is the proportion correct in 1998, as given in the item file.

Click a board to open its HD redraw. All positions, with FENs, are in [data/choose_a_move_items.csv](../../data/choose_a_move_items.csv); where the positions come from is summarised in [sources](../../docs/sources.md#the-positions).

| Board (1998 original) | Item | Block | Source | Solution | Accuracy 1998 |
| --- | --- | --- | --- | --- | --- |
| <a href="hd/A01_ej1wb1-b7.svg"><img src="original/A01_ej1wb1-b7.gif" width="110" alt="A1"></a> | 1 | Tactical | Wagenmakers (new item), no. 1 | b1-b7 (Rxb7+) | .94 |
| <a href="hd/A02_ej3we4-d6.svg"><img src="original/A02_ej3we4-d6.gif" width="110" alt="A2"></a> | 2 | Tactical | Wagenmakers (new item), no. 3 | e4-d6 (Nxd6) | .95 |
| <a href="hd/A03_bl193wc4-f7.svg"><img src="original/A03_bl193wc4-f7.gif" width="110" alt="A3"></a> | 3 | Tactical | Bloch (1994), no. 193 | c4-f7 (Qxf7) | .93 |
| <a href="hd/A04_bl373we1-h1.svg"><img src="original/A04_bl373we1-h1.gif" width="110" alt="A4"></a> | 4 | Tactical | Bloch (1994), no. 373 | e1-h1 (Rh1+) | .74 |
| <a href="hd/A05_bl805wg1-g8.svg"><img src="original/A05_bl805wg1-g8.gif" width="110" alt="A5"></a> | 5 | Tactical | Bloch (1994), no. 805 | g1-g8 (Rg8#) | .90 |
| <a href="hd/A06_bl14we1-e5.svg"><img src="original/A06_bl14we1-e5.gif" width="110" alt="A6"></a> | 6 | Tactical | Bloch (1994), no. 14 | e1-e5 (Rxe5) | .71 |
| <a href="hd/A07_bl455wg7-h7.svg"><img src="original/A07_bl455wg7-h7.gif" width="110" alt="A7"></a> | 7 | Tactical | Bloch (1994), no. 455 | g7-h7 (Rh7+) | .70 |
| <a href="hd/A08_bl201wc5-c6.svg"><img src="original/A08_bl201wc5-c6.gif" width="110" alt="A8"></a> | 8 | Tactical | Bloch (1994), no. 201 | c5-c6 (c6+) | .54 |
| <a href="hd/A09_bl306wd4-e4.svg"><img src="original/A09_bl306wd4-e4.gif" width="110" alt="A9"></a> | 9 | Tactical | Bloch (1994), no. 306 | d4-e4 (Re4) | .50 |
| <a href="hd/A10_bl807wd4-h8.svg"><img src="original/A10_bl807wd4-h8.gif" width="110" alt="A10"></a> | 10 | Tactical | Bloch (1994), no. 807 | d4-h8 (Qh8+) | .38 |
| <a href="hd/A11_bl25wf6-f7.svg"><img src="original/A11_bl25wf6-f7.gif" width="110" alt="A11"></a> | 11 | Tactical | Bloch (1994), no. 25 | f6-f7 (Rf7) | .63 |
| <a href="hd/A12_bl524wd6-d8.svg"><img src="original/A12_bl524wd6-d8.gif" width="110" alt="A12"></a> | 12 | Tactical | Bloch (1994), no. 524 | d6-d8 (Rd8+) | .26 |
| <a href="hd/A13_bl617wg3-g7.svg"><img src="original/A13_bl617wg3-g7.gif" width="110" alt="A13"></a> | 13 | Tactical | Bloch (1994), no. 617 | g3-g7 (Rxg7) | .46 |
| <a href="hd/A14_bl29wb7-e7.svg"><img src="original/A14_bl29wb7-e7.gif" width="110" alt="A14"></a> | 14 | Tactical | Bloch (1994), no. 29 | b7-e7 (Qxe7+) | .35 |
| <a href="hd/A15_bl237wh6-h4.svg"><img src="original/A15_bl237wh6-h4.gif" width="110" alt="A15"></a> | 15 | Tactical | Bloch (1994), no. 237 | h6-h4 (Qh4) | .09 |
| <a href="hd/A16_bl407wh5-g6.svg"><img src="original/A16_bl407wh5-g6.gif" width="110" alt="A16"></a> | 16 | Tactical | Bloch (1994), no. 407 | h5-g6 (Qg6) | .19 |
| <a href="hd/A17_bl538wb5-e8.svg"><img src="original/A17_bl538wb5-e8.gif" width="110" alt="A17"></a> | 17 | Tactical | Bloch (1994), no. 538 | b5-e8 (Be8) | .38 |
| <a href="hd/A18_bl113wa2-a6.svg"><img src="original/A18_bl113wa2-a6.gif" width="110" alt="A18"></a> | 18 | Tactical | Bloch (1994), no. 113 | a2-a6 (Rxa6) | .15 |
| <a href="hd/A19_bl414wg5-d2.svg"><img src="original/A19_bl414wg5-d2.gif" width="110" alt="A19"></a> | 19 | Tactical | Bloch (1994), no. 414 | g5-d2 (Bd2) | .09 |
| <a href="hd/A20_bl526wc5-e4.svg"><img src="original/A20_bl526wc5-e4.gif" width="110" alt="A20"></a> | 20 | Tactical | Bloch (1994), no. 526 | c5-e4 (Ne4) | .22 |
| <a href="hd/A21_S69wa2-a4.svg"><img src="original/A21_S69wa2-a4.gif" width="110" alt="A21"></a> | 21 | Positional | Suetin (1976), no. 69 | a2-a4 (a4) | .94 |
| <a href="hd/A22_ej6wc1-a3.svg"><img src="original/A22_ej6wc1-a3.gif" width="110" alt="A22"></a> | 22 | Positional | Wagenmakers (new item), no. 6 | c1-a3 (Ba3) | .41 |
| <a href="hd/A23_ej2wb5-c6.svg"><img src="original/A23_ej2wb5-c6.gif" width="110" alt="A23"></a> | 23 | Positional | Wagenmakers (new item), no. 2 | b5-c6 (Bxc6) | .74 |
| <a href="hd/A24_E27wb2-b4.svg"><img src="original/A24_E27wb2-b4.gif" width="110" alt="A24"></a> | 24 | Positional | Euwe, no. 27 | b2-b4 (b4) | .23 |
| <a href="hd/A25_S13wg2-f1.svg"><img src="original/A25_S13wg2-f1.gif" width="110" alt="A25"></a> | 25 | Positional | Suetin (1976), no. 13 | g2-f1 (Bf1) | .20 |
| <a href="hd/A26_S49wf2-g1.svg"><img src="original/A26_S49wf2-g1.gif" width="110" alt="A26"></a> | 26 | Positional | Suetin (1976), no. 49 | f2-g1 (Bg1) | .15 |
| <a href="hd/A27_E45wd1-d5.svg"><img src="original/A27_E45wd1-d5.gif" width="110" alt="A27"></a> | 27 | Positional | Euwe, no. 45 | d1-d5 (Rd5) | .18 |
| <a href="hd/A28_S102wf3-e4.svg"><img src="original/A28_S102wf3-e4.gif" width="110" alt="A28"></a> | 28 | Positional | Suetin (1976), no. 102 | f3-e4 (Qe4) | .24 |
| <a href="hd/A29_S25wg2-f3.svg"><img src="original/A29_S25wg2-f3.gif" width="110" alt="A29"></a> | 29 | Positional | Suetin (1976), no. 25 | g2-f3 (Bf3) | .06 |
| <a href="hd/A30_S261we2-e3.svg"><img src="original/A30_S261we2-e3.gif" width="110" alt="A30"></a> | 30 | Positional | Suetin (1976), no. 261 | e2-e3 (Re3) | .04 |
| <a href="hd/A31_ej5wc7-c8.svg"><img src="original/A31_ej5wc7-c8.gif" width="110" alt="A31"></a> | 31 | Endgame | Wagenmakers (new item), no. 5 | c7-c8 (c8=Q+) | .98 |
| <a href="hd/A32_ej2wc2-c4.svg"><img src="original/A32_ej2wc2-c4.gif" width="110" alt="A32"></a> | 32 | Endgame | Wagenmakers (new item), no. 2 | c2-c4 (c4) | .88 |
| <a href="hd/A33_ej4wc6-b4.svg"><img src="original/A33_ej4wc6-b4.gif" width="110" alt="A33"></a> | 33 | Endgame | Wagenmakers (new item), no. 4 | c6-b4 (Nb4) | .89 |
| <a href="hd/A34_po171wd6-e5.svg"><img src="original/A34_po171wd6-e5.gif" width="110" alt="A34"></a> | 34 | Endgame | Portisch and Sárközy (1986), no. 171 | d6-e5 (Ke5) | .77 |
| <a href="hd/A35_po55wa5-a6.svg"><img src="original/A35_po55wa5-a6.gif" width="110" alt="A35"></a> | 35 | Endgame | Portisch and Sárközy (1986), no. 55 | a5-a6 (a6) | .53 |
| <a href="hd/A36_po386wc2-b2.svg"><img src="original/A36_po386wc2-b2.gif" width="110" alt="A36"></a> | 36 | Endgame | Portisch and Sárközy (1986), no. 386 | c2-b2 (Rb2) | .15 |
| <a href="hd/A37_po551wf8-g6.svg"><img src="original/A37_po551wf8-g6.gif" width="110" alt="A37"></a> | 37 | Endgame | Portisch and Sárközy (1986), no. 551 | f8-g6 (Ng6) | .18 |
| <a href="hd/A38_po313wh8-h3.svg"><img src="original/A38_po313wh8-h3.gif" width="110" alt="A38"></a> | 38 | Endgame | Portisch and Sárközy (1986), no. 313 | h8-h3 (Rh3) | .39 |
| <a href="hd/A39_po252we8-g7.svg"><img src="original/A39_po252we8-g7.gif" width="110" alt="A39"></a> | 39 | Endgame | Portisch and Sárközy (1986), no. 252 | e8-g7 (Ng7) | .23 |
| <a href="hd/A40_po167wf4-g3.svg"><img src="original/A40_po167wf4-g3.gif" width="110" alt="A40"></a> | 40 | Endgame | Portisch and Sárközy (1986), no. 167 | f4-g3 (Bg3) | .28 |

**1998 answers.** [data/responses_1998/choose_a_move_choices.csv](../../data/responses_1998/choose_a_move_choices.csv) lists every move chosen on each item, with the players' mean Elo and response time; [item_summary.csv](../../data/responses_1998/item_summary.csv) gives each item's mean score, response time and correlation with Elo.

---

[Overview](../../README.md) · [2. Motivation questionnaire →](../2_motivation/README.md)
