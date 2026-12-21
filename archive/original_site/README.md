# Materials from the original ACT web site

*Part of the [Amsterdam Chess Test archive](../../README.md).*

Everything in this folder comes from one page: the Amsterdam Chess Test page on Han van der Maas's University of Amsterdam website (`users.fmg.uva.nl/hvandermaas/chesshtml/act.htm`). The page is no longer online and survives only in the Wayback Machine ([archived copy](https://web.archive.org/web/2009/http://users.fmg.uva.nl/hvandermaas/chesshtml/act.htm)). It linked to the 2004 talk, the game file and the photos kept here, alongside the item files, the 1998 data and the papers (see [docs/archived_site_files.txt](../../docs/archived_site_files.txt)). Two files here, the author note and the 2004 online test file, come instead from a copy of the site that the authors supplied in December 2026 (see [below](#the-authors-copy-december-2026)).

The original slides, game file and photos are the work of Han L. J. van der Maas and Eric-Jan Wagenmakers and are not covered by this repository's licence; see [licence and rights](../../README.md#licence-and-rights). The English translation of the slides was prepared for this archive.

| File | What it is |
| --- | --- |
| [ACTmaas.ppt](ACTmaas.ppt) | The original slides, as linked from the page ("Lezing voor Amsterdam Chess Tournament, July 2004 (Dutch)"): "Schaakpsychologie", a talk in Dutch by Han van der Maas for the Amsterdam Chess Tournament, July 2004 (23 slides) |
| [ACTmaas_rendered.pdf](ACTmaas_rendered.pdf) | The same slides converted to PDF with LibreOffice, so they can be viewed on GitHub; fonts may differ slightly from the original |
| [translation/](translation) | An unofficial English translation of all 23 slides, prepared for this archive, as PowerPoint ([.pptx](translation/ACTmaas_English_translation.pptx)) and [PDF](translation/ACTmaas_English_translation.pdf) |
| [slides/](slides) | Three slides as images: the test instructions (slide 10), the recall screen (slide 12) and the results for one item (slide 14) |
| [Liss.pgn](Liss.pgn) | The authors' own file of the predict-a-move game, Liss vs Hector, Copenhagen 1996. Its moves match the game used in this archive exactly. |
| [photos/](photos) | Five photos of the testing at the 1998 Dutch open championship in Dieren |
| [authornote.htm](authornote.htm) | The author note of the 2005 paper, as linked from the page: the authors' acknowledgements (see [below](#the-author-note)) |
| [online_test_2004/](online_test_2004/README.md) | `problems.dat`, the problem file of the "chess test (under construction)" linked from the page: a 2004 multiple choice online version built from 30 ACT tactical items |

## The slides

The talk introduces chess psychology, then presents the ACT and its results. It is the only surviving source for the test's instructions and for an original recall screen.

| Slide | Title (Dutch) | Content |
| --- | --- | --- |
| 1 | Schaakpsychologie | Title: Han van der Maas, ACT, 2004 |
| 2 to 7 | Common sense; Waarom is schaken interessant voor de psychologie?; Onderzoeksvragen; Geschiedenis; Resultaten schaakonderzoek; Maar veel nog onduidelijk | Chess psychology: why chess interests psychologists, research questions, a history of chess research and its open problems |
| 8 to 9 | Psychometrie van het schaken; Antwoord: ja | Can chess skill be measured? Elo ratings work but take 20 to 40 games, so can a test estimate them? |
| 10 | Voorbeeld | **The choose-a-move instructions**, beside the test screen showing item A18 (see the [choose-a-move A page](../../subtests/1_choose_a_move_A/README.md#instructions)) |
| 11 | Zes computer testen | The six subtests, with an example of each |
| 12 | Geheugen test | **The recall probe screen**: an empty board with the probe square marked |
| 13 | Afname | Testing at the Dutch open championship, Dieren 1998, with a photo of the room |
| 14 | Resultaten | Item A18: every move chosen, with the players' mean Elo, response time and number |
| 15 | Meer voorbeelden | The same for items B24 and B34 |
| 16 | Motivatie en kennis | Answers to one motivation and one verbal knowledge item, by Elo |
| 17 | Relatie van de testscore met rating | Correlation of each subtest and subscale with Elo, for accuracy and speed weighted scores |
| 18 | Validiteit; Geheugen | The test works the same at all rating levels; stronger players also recall random positions better |
| 19 | TPR | Tournament performance rating: choose-a-move and motivation add to Elo in predicting it |
| 20 | Voorspelt de test toekomstige rating? | Correlations with Elo rise over the following two years |
| 21 | Leeftijd en geslacht | Younger players' Elo underestimates their skill, by almost 4 Elo points per year of age |
| 22 to 23 | Conclusies; Toekomst | Conclusions and future work (adaptive testing, online testing) |

### Where the slides differ from the paper and the item files

* **Number of items.** The instructions on slide 10 say the test has 30 problems and starts with 2 easy examples. The paper, the item files and the data have 40 items per choose-a-move form, and the paper mentions 3 practice items. The slide probably shows an earlier or online version of the instructions.
* **Number of players.** Slide 13 counts 215 players with a Dutch or FIDE rating, 159 of them with a tournament performance rating. The data file holds 259 players, 237 of them with an Elo rating in the file. The counts on slides 14 and 15 are slightly lower than in [data/responses_1998](../../data/responses_1998) for the same reason.
* **Illegal answers.** Slide 15 lists 12 players who promoted a pawn on g8 in item B34 (g8D). With the king in check that move is illegal, and the data score it 0.

## The photos

The photos show the test stations, marked "de UvA Schaaktest", among the tournament tables at Dieren in 1998, and the playing hall. `act_page_photo.jpg` appeared on the ACT page itself (with a smaller copy, not kept here); `chess1.jpg`, `chess3.jpg`, `chess4.jpg` and `chess5.jpg` were linked from it as photos 1 to 4.

| | |
| --- | --- |
| ![Test stations under the sign "de UvA Schaaktest"](photos/act_page_photo.jpg) | ![The playing hall in Dieren](photos/chess3.jpg) |

## The author note

The page linked to an author note, the acknowledgements of van der Maas and Wagenmakers (2005). It is kept here as [authornote.htm](authornote.htm). It credits the people behind the test:

* **Harry Vorst** constructed the motivation questionnaire.
* **Sandra de Blécourt** and **Jaap Kamminga** helped construct the tests and collect the data.
* **Karel van der Weide** (International Master) and **Dimitri Reinderman** (Grandmaster) checked the test items and suggested improvements.
* **Conor Dolan** assisted with the LISREL analysis and **Willemijn Roorda** with the response time analysis.
* The authors also thank the organising committee of the 1998 open Dutch chess championship in Dieren, the Royal Dutch Chess Federation (KNSB) as represented by Patrick Razenberg, and Neil Charness, Anders Ericsson and Fernand Gobet for comments on a draft of the paper.

## The authors' copy (December 2026)

In December 2026 Han van der Maas sent Declan Grindrod a copy of the folder behind the ACT page (`chesshtml`, with file dates from 2002 to 2010). It is the same site that the Wayback Machine archived, and it confirms the recovery:

* All 160 choose-a-move diagrams (forms A and B) and the composite recall figure are byte for byte identical to the images in `subtests/*/original/`.
* The item pages (choose-a-move A and B, motivation and verbal knowledge in English and Dutch, recall, predict-a-move scoring), the game file and the photos match the copies already recovered. Its `chess2.jpg`, not linked from the page, is the same file as `act_page_photo.jpg`.
* Two files were not in the Wayback Machine's captures and are added from it: the author note and `problems.dat`.

The copy does not contain the 1998 data file, the 2004 slides, the papers, the ACT program itself, the three practice items of the 1998 test or a picture of the recall answer screen.

## Terms of use set by the authors

The ACT page offered the 1998 data file with the note: "Data can be freely used for non-commercial research. Refer to our paper in publications about the data."
