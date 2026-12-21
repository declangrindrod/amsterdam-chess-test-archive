# Amsterdam Chess Test (ACT) archive: Original items, answer keys, FEN transcriptions and HD diagram redraws

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24689104.svg)](https://doi.org/10.5281/zenodo.24689104)

> **The Amsterdam Chess Test was created by [Han L. J. van der Maas](https://www.uva.nl/en/profile/m/a/h.l.j.vandermaas/h.l.j.vandermaas.html) and [Eric-Jan Wagenmakers](https://www.uva.nl/en/profile/w/a/e.m.wagenmakers/e.m.wagenmakers.html) at the University of Amsterdam.** They designed the test and its six subtests, selected and set the items, wrote the scoring keys and drew the original diagrams. Of the 80 choose-a-move positions, 66 come from published problem books, credited in [sources](docs/sources.md#the-positions), and 14 were written by Wagenmakers. This repository preserves their materials and adds transcriptions and redraws made for this archive. If you use any of it, please cite both their paper and this archive ([citation below](#citing-this-archive)):
>
> van der Maas, H. L. J., & Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. *The American Journal of Psychology, 118*(1), 29–60. https://doi.org/10.2307/30039042

This repository holds the original Amsterdam Chess Test (ACT), as given to 259 players at the 1998 Dutch open championship in Dieren: every item, answer key and scoring rule of its six subtests, the original diagrams for all 98 board positions, redraws of every position in high definition (HD), machine-readable versions of all items and keys, a summary of every answer given in 1998, and the scripts that check the data and draw the boards. It is not affiliated with or endorsed by the original authors.

## The six subtests

The Amsterdam Chess Test (ACT) is a computer test of chess skill with six subtests, taking about one hour.

Before the tests, players answered general questions: name, sex, age, rating, nationality, hours of practice per week, rated games in the last year and computer experience. All tasks were answered with the mouse, in Dutch or English.

The order was chosen to mix test formats, because pilot testing showed that choose-a-move and predict-a-move were mentally demanding.

**Languages.** Players took the ACT in Dutch or English. The verbal knowledge and motivation items are given here in both languages, from the authors' original files; the four board tasks show only chess positions.

| Order | Subtest | Items | Time per item | Answer | Scoring | On its page |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Choose-a-move A](subtests/1_choose_a_move_A/README.md) | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | Drag the best move for White | 1 = best move, 0 = any other | 40 original boards + HD, solutions |
| 2 | [Motivation questionnaire](subtests/2_motivation/README.md) | 30 (3 traits of 10) | 10 s | 5-point agreement scale | 1 to 5, contraindicative items reversed | 30 statements, subscales, keying |
| 3 | [Predict-a-move](subtests/3_predict_a_move/README.md) | 42 (12 opening, 17 middlegame, 13 endgame) | 30 s | Drag the move White should play in a grandmaster game | 0 to 5 points per move | the game, 42 boards (HD), scoring list |
| 4 | [Verbal knowledge](subtests/4_verbal_knowledge/README.md) | 18 (5 opening, 5 middlegame, 5 endgame, 3 imagery) | 15 s | Pick 1 of 4 options | 1 = correct, 0 = wrong | 18 questions, answer key |
| 5 | [Recall](subtests/5_recall/README.md) | 18 | 10 s view, 2 s blank, 10 s answer | Pick the piece that stood on a marked square | 1 = correct, 0 = wrong | 18 original boards + HD, answers |
| 6 | [Choose-a-move B](subtests/6_choose_a_move_B/README.md) | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | Drag the best move for White | 1 = best move, 0 = any other | 40 original boards + HD, solutions |

**Where the details come from.** Procedures and timings are from the published paper. Item content, solutions and keys are from the item files on van der Maas's Chess Psychology page, archived by the Wayback Machine in 2019. Every key was checked against the 1998 data file (opennkweb.sav), and they agree exactly. In December 2026 the authors supplied their own copy of the ACT web site, and its item pages and all 160 choose-a-move diagrams match the recovered ones exactly ([details](archive/original_site/README.md#the-authors-copy-december-2026)). The paper's text says the verbal test had 15 questions; the item files, the data and the paper's own table all show 18. The item files are listed in [sources](docs/sources.md#the-original-item-files).

| Original (1998) | HD redraw |
| --- | --- |
| ![Choose-a-move A item 12, original](subtests/1_choose_a_move_A/original/A12_bl524wd6-d8.gif) | <img src="subtests/1_choose_a_move_A/hd/A12_bl524wd6-d8.svg" width="258" alt="Choose-a-move A item 12, HD redraw"> |

## Repository layout

```
subtests/
  1_choose_a_move_A/     README.md (task, scoring, all 40 items with boards and solutions), original/, hd/
  2_motivation/          README.md (all 30 statements in English and Dutch, subscales, keying)
  3_predict_a_move/      README.md (the game, all 42 items with boards, full scoring list), hd/
  4_verbal_knowledge/    README.md (all 18 questions in English and Dutch, answer key)
  5_recall/              README.md (all 18 items with boards and answers), original/, hd/
  6_choose_a_move_B/     README.md, original/, hd/
data/                    every item and key as CSV; README.md explains every column
  choose_a_move_items.csv      both forms: source, FEN, solution, 1998 accuracy, image paths
  recall_items.csv             FEN, probe square, correct answer, 1998 results
  predict_a_move_items.csv     FEN, Liss's move, Hector's reply, maximum points
  predict_a_move_scoring.csv   every move that earns points (136), with its points
  verbal_knowledge_items.csv   question and four options (English and Dutch), key, 1998 results
  motivation_items.csv         statement (English and Dutch), subscale, direction, reverse scoring
  responses_1998/              every answer given in 1998, summarised per item and per answer
scripts/                 check the data, draw the HD boards, summarise the 1998 answers
docs/
  scoring.md             speed weighted scores (CISRT), totals and subscales, published reliabilities
  recovery.md            how the original images were recovered, and the checks on the transcriptions
  sources.md             the test, the problem books, the original item files, software and data
  archived_site_files.txt   every file on the two archived ACT web sites
  wayback_links.md       links to the archived pages, data file and papers in the Wayback Machine
archive/
  original_site/         from the lost ACT page of van der Maas's UvA website: the 2004 talk (original
                         and English translation), the authors' game file, photos of the 1998 testing,
                         the paper's author note and the 2004 online test file (problems.dat)
  screenshot_stopgap/    superseded screenshot crops, kept to document the recovery
CITATION.cff
LICENSE                  CC BY 4.0, for this archive's own work (see below)
```

In each subtest folder, `original/` holds the 1998 diagrams and `hd/` the redraws (SVG and 2000 px PNG). File names start with the task letter and item number (A, B, R, P), followed by the item code where there is one.

## How the images were recovered

The test's web pages went offline years ago. The recovery started from the `AmsterdamChess` data set in the LNIRT R package, which led back to the authors' own pages in the Wayback Machine. All 98 board positions were recovered as the original images; the 42 predict-a-move boards, which were never published as images, were redrawn from the game score. The full account, with the checks on every transcription, is in [docs/recovery.md](docs/recovery.md).

## Credit and citation

### The test

The Amsterdam Chess Test is the work of **[Han L. J. van der Maas](https://www.uva.nl/en/profile/m/a/h.l.j.vandermaas/h.l.j.vandermaas.html)** and **[Eric-Jan Wagenmakers](https://www.uva.nl/en/profile/w/a/e.m.wagenmakers/e.m.wagenmakers.html)** (University of Amsterdam). Others helped build it: according to the paper's author note, Harry Vorst constructed the motivation questionnaire, Sandra de Blécourt and Jaap Kamminga helped construct the tests and collect the data, and IM Karel van der Weide and GM Dimitri Reinderman checked the items (full text in [archive/original_site](archive/original_site/README.md#the-author-note)). Cite their paper, given at the top of this page, whenever you use, adapt or report on this material. In BibTeX:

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

The problem books the positions come from, the original item files, and the software and data used are credited in [docs/sources.md](docs/sources.md).

### Citing this archive

The recovery, FEN transcriptions, checks and HD redraws were done by Declan Grindrod (University of Melbourne, ORCID [0009-0005-4255-9800](https://orcid.org/0009-0005-4255-9800)). If you use them, please cite this archive as well as the original paper:

Grindrod, D. (2026). *Amsterdam Chess Test (ACT) archive: Original items, answer keys, FEN transcriptions and HD diagram redraws* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24689104

```bibtex
@misc{grindrod2026actarchive,
  author    = {Grindrod, Declan},
  orcid     = {0009-0005-4255-9800},
  title     = {Amsterdam Chess Test ({ACT}) archive: Original items, answer keys, {FEN} transcriptions and {HD} diagram redraws},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24689104},
  url       = {https://doi.org/10.5281/zenodo.24689104},
  note      = {Data set}
}
```

GitHub's "Cite this repository" button gives this citation, from [`CITATION.cff`](CITATION.cff), which also lists the original paper as a reference.

## Licence and rights

**This archive's own work** is licensed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](LICENSE). You may share and adapt it for any purpose, as long as you credit it (see [Citing this archive](#citing-this-archive)) and say what you changed. This covers:

* the HD redraws in `subtests/*/hd/`, including the reconstructed recall answer screens;
* the transcriptions and tables in [data/](data), including the summaries of the 1998 answers;
* the documentation (the README files and [docs/](docs));
* the code in [scripts/](scripts).

**The original test materials are not covered by this licence.** The Amsterdam Chess Test, its items, keys and scoring rules, the original 1998 diagrams in `subtests/*/original/` and the materials from their website in `archive/original_site/` belong to van der Maas and Wagenmakers. They are kept here for research use, with credit to the authors. Their ACT page set these terms for the 1998 data: "Data can be freely used for non-commercial research. Refer to our paper in publications about the data." For any other use, please contact the original authors. The choose-a-move positions themselves come from the problem books credited in [docs/sources.md](docs/sources.md#the-positions).
