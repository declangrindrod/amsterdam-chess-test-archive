# Amsterdam Chess Test (ACT) archive

> **The Amsterdam Chess Test was created by Han L. J. van der Maas and Eric-Jan Wagenmakers at the University of Amsterdam.** They designed the test and its six subtests, selected and set the items, wrote the scoring keys and drew the original diagrams. Most choose-a-move positions come from published problem books, credited [below](#the-positions). This repository preserves their materials and adds transcriptions and redraws made for this archive. If you use any of it, please cite their paper:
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

The recovery, FEN transcriptions, checks and HD redraws were done by Declan Grindrod (University of Melbourne). If you use them, please cite this archive as well as the original paper:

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
