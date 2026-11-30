# Amsterdam Chess Test (ACT) archive

> **The Amsterdam Chess Test was created by Han L. J. van der Maas and Eric-Jan Wagenmakers at the University of Amsterdam.** All test items, positions, keys and original diagrams are their work. This repository only preserves and documents them. If you use any of this material, please cite their paper:
>
> van der Maas, H. L. J., & Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. *The American Journal of Psychology, 118*(1), 29–60. https://doi.org/10.2307/30039042

This repository holds the position diagrams of the original ACT, as van der Maas and Wagenmakers gave it to 259 players at the 1998 Dutch open championship in Dieren. It includes all 98 original board images, high resolution redraws of every position, and FEN transcriptions with solutions and recall answers.

The originals were recovered from the authors' own Chess Psychology web pages at the University of Amsterdam, as archived by the Wayback Machine. The archive was assembled by Declan Grindrod for PhD Project 3 (chess as a proxy of expertise under hypoxia) at the Centre for Brain, Mind and Markets, University of Melbourne. It is not affiliated with or endorsed by the original authors. The full task reference (item tables, keys, timings, scoring and the recovery log) is the document *The original Amsterdam Chess Test (ACT): complete task reference*.

## About the ACT

The ACT is a computer test of chess skill with six subtests, taking about one hour. All answers were given with the mouse.

| Order | Subtest | Items | Time per item | Images in this repo |
| --- | --- | --- | --- | --- |
| 1 | Choose-a-move A | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | 40 originals + HD |
| 2 | Motivation questionnaire | 30 | 10 s | none (text only) |
| 3 | Predict-a-move | 42 (Liss vs Hector, 1996) | 30 s | HD redraws only (no originals exist) |
| 4 | Verbal knowledge | 18 | 15 s | none (text only) |
| 5 | Recall | 18 | 10 s view, 2 s blank, 10 s answer | 18 originals + composite figure + HD |
| 6 | Choose-a-move B | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | 40 originals + HD |

## Repository layout

```
images/
  original/                          the images used in the 1998 test (98 boards + 1 figure)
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

File names start with the task letter and item number: A for choose-a-move A, B for form B, R for recall, P for predict-a-move. The item number links each image to its row in the CSV files and in the task reference.

* **Choose-a-move codes** give the source (bl Bloch, S Suetin, po Portisch and Sárközy, E Euwe, ej new items by Wagenmakers), the problem number, `w` for White to move, and the solution from square to square. So `A12_bl524wd6-d8` is form A item 12, Bloch problem 524, White plays d6 to d8.
* **Recall codes** give the number of pieces (016 = 0 to 16, 1724 = 17 to 24, 2532 = 25 to 32) and the position type, as labelled in the original figure; codes starting with r are random positions.
* **Predict-a-move** file names include the move played, e.g. `P26_after_Liss_Nxh6` (check signs are dropped from file names).

| Original (1998) | HD redraw |
| --- | --- |
| ![Choose-a-move A item 12, original](images/original/choose_a_move_A/A12_bl524wd6-d8.gif) | <img src="images/hd/choose_a_move_A/A12_bl524wd6-d8.svg" width="258" alt="Choose-a-move A item 12, HD redraw"> |

## Where the originals came from

| Set | Items | Source | Format |
| --- | --- | --- | --- |
| Choose-a-move A | 13, 15 to 25, 27 to 30, 35 to 37 (19 items) | Wayback Machine download of van der Maas's Chess Psychology page, saved 18 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move A | 1 to 12, 14, 26, 31 to 34, 38 to 40 (21 items) | Wayback Machine captures of 26 Apr 2019, found through its file index (CDX API) on 30 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move B | all 40 | Saved copy of the archived form B item page | GIF, 258 x 258 px |
| Recall | all 18 | One composite figure (`recall_files/image003.gif`, saved here as `recall_all_positions_original_figure.gif`), cut into 18 boards | GIF figure, 1033 x 1428 px; boards saved as 256 px PNG |

The original pages were hosted at `hvandermaas.socsci.uva.nl`. The saved copy of the form A page kept none of its diagrams, so 21 boards were first cut from a full page screenshot (`images/screenshot_stopgap/`). The original GIFs were later found through the Wayback Machine's file index, and each was compared pixel by pixel with its crop: all 21 show the same position.

## Transcription and checks

Pieces were read from each original image (yellow pieces are White, grey are Black) and converted to FEN, then checked by eye on a sample of boards. In addition:

* every choose-a-move solution is a legal move for White in its transcribed position (80 of 80);
* every board has exactly one king per side, and no side not to move is in check;
* every recall probe square holds the answer given in the original `recall.htm` (18 of 18);
* all keys agree with the 1998 data file (`opennkweb.sav`).

Item A31 (c7 to c8) is a pawn promotion and the item code does not name the piece; a queen is assumed.

## About the HD redraws

The HD images were drawn with [python-chess](https://python-chess.readthedocs.io/) as SVG and 2000 px PNG, keeping the ACT's light and dark blue squares and adding board coordinates.

* **Recall** items have three images: the position, the blank answer board with the probe square marked by a black circle, and the full answer screen. No original answer screen survives. The layout used here (12 piece types to the right of the board, black row above white, each ordered king, queen, rook, bishop, knight, pawn, with an Empty square below) is a reconstruction consistent with the paper's description.
* **Predict-a-move** has no original images: the archived web page drew its board with a script and the test program's screens were never published. The 42 positions were redrawn from the game score of Liss vs Hector, Politiken Cup 1996 (C88, 1-0). Item 42 has no reply board because Black resigned.

## Credit and citation

### The test

The Amsterdam Chess Test, its six subtests, item selection, scoring keys and the original diagrams were designed by **Han L. J. van der Maas** and **Eric-Jan Wagenmakers** (University of Amsterdam). Cite their paper whenever you use, adapt or report on this material:

van der Maas, H. L. J., & Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. *The American Journal of Psychology, 118*(1), 29–60. https://doi.org/10.2307/30039042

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

The ACT authors took most choose-a-move positions from published problem collections, credited here as in their paper. The items coded ej are new positions written by Wagenmakers.

* Bloch, M. (1994). *The art of combination.* London: International Chess Enterprises. (codes bl)
* Suetin, A. (1976). *Schachstrategie für Fortgeschrittene* (Vols. 1 and 2). Berlin: Sportverlag. (codes S)
* Portisch, L., & Sárközy, B. (1986). *Endspiele.* Thun, Switzerland: Harri Deutsch. (codes po)
* Euwe (codes E): the paper names no Euwe source, so these items are identified only by their codes.

Predict-a-move replays the game Liss vs Hector, Politiken Cup, Copenhagen, 1996.

### This archive

The recovery from the Wayback Machine, the FEN transcriptions, the checks and the HD redraws were done by Declan Grindrod (University of Melbourne). The HD images were drawn with [python-chess](https://python-chess.readthedocs.io/). The recall answer screen and the predict-a-move boards are reconstructions, not original ACT materials (see above).

### Citing this archive

If you use the recovered images, FEN transcriptions or HD redraws, please cite this archive as well as the original paper:

Grindrod, D. (2026). *Amsterdam Chess Test (ACT) archive: Original diagrams, FEN transcriptions and HD redraws* (Version 1.0) [Data set]. GitHub. https://github.com/declangrindrod/amsterdam-chess-test-archive

```bibtex
@misc{grindrod2026actarchive,
  author       = {Grindrod, Declan},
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
