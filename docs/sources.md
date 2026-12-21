# Sources

*Part of the [Amsterdam Chess Test archive](../README.md).*

## The test

van der Maas, H. L. J., & Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. *The American Journal of Psychology, 118*(1), 29–60. https://doi.org/10.2307/30039042

Procedures, timings, reliabilities and validities come from this paper. See the [README](../README.md#credit-and-citation) for the BibTeX entry.

## The positions

The ACT authors took most choose-a-move positions from published problem collections. The items coded ej are new positions written by Wagenmakers. The books below are those named in the paper's reference list.

* Bloch, M. (1994). *The art of combination.* London: International Chess Enterprises. (codes bl)
* Suetin, A. (1976). *Schachstrategie für Fortgeschrittene* [Chess strategy for advanced players] (Vols. 1 and 2). Berlin: Sportverlag. (codes S)
* Portisch, L., & Sárközy, B. (1986). *Endspiele.* Thun, Switzerland: Harri Deutsch. (codes po)
* The paper prints the Portisch and Sárközy title and name as "Enspiele" and "Srközy".
* Euwe (codes E): the paper names no Euwe source, so these items are identified only by their codes.

Predict-a-move uses the game Eran Liss vs Jonny Hector, Politiken Cup (18th Copenhagen Open), round 5, 1996, 1-0.

Number of items from each source, by form and block (tactical / positional / endgame).

| Source | Code | Choose-a-move A | Choose-a-move B | Total |
| --- | --- | --- | --- | --- |
| Bloch (1994), *The art of combination* | bl | 18 / 0 / 0 | 18 / 0 / 0 | 36 |
| Suetin (1976), *Schachstrategie für Fortgeschrittene* | S | 0 / 6 / 0 | 0 / 5 / 0 | 11 |
| Portisch & Sárközy (1986), *Endspiele* | po | 0 / 0 / 7 | 0 / 0 / 8 | 15 |
| Euwe (source not named in the paper) | E | 0 / 2 / 0 | 0 / 2 / 0 | 4 |
| New positions by Wagenmakers | ej | 2 / 2 / 3 | 2 / 3 / 2 | 14 |
| **All** | | 20 / 10 / 10 | 20 / 10 / 10 | 80 |

## The 2004 talk

van der Maas, H. L. J. (2004, July). *Schaakpsychologie* [Talk, in Dutch, for the Amsterdam Chess Tournament]. Slides linked from the ACT page of his University of Amsterdam website; kept in [archive/original_site](../archive/original_site/README.md), with an unofficial English translation. The source of the choose-a-move instructions and the only original image of a recall screen.

## The original item files

Item content, solutions and keys come from the item files on van der Maas's Chess Psychology page, as archived by the Wayback Machine. The local file names are those of Declan's saved copies. Links to the archived copies are in [wayback_links.md](wayback_links.md), and every file on the two sites is listed in [archived_site_files.txt](archived_site_files.txt).

- Item files from van der Maas's Chess Psychology page (hvandermaas.socsci.uva.nl), archived by the Wayback Machine on 27 April 2019, saved in Desktop/Project3_Chess:
    - opgainfo.htm (WaybackMachine/opgainfo.html): choose-a-move A items and accuracy
    - form B item file (WaybackMachine/1.html): choose-a-move B items and accuracy
    - vragenspiriteng.htm (WaybackMachine/fully agree.html): motivation items and keying
    - liss.htm (WaybackMachine/LISS scoring: Move and points per move.html): predict-a-move scoring list
    - vragenverbaleng.htm (WaybackMachine/2.html) and vragenverbalnl.htm (from_Chess_site/ACT_vragenverbalnl.htm): verbal knowledge items and key
    - recall.htm (WaybackMachine/recall.htm): recall order, probe squares and answers
- 1998 ACT data, opennkweb.sav (259 players), used to check every key and to recover subscales and the CISRT rule.

## The authors' copy of the web site

In December 2026 Han van der Maas supplied a copy of the folder behind the ACT page (`users.fmg.uva.nl/hvandermaas/chesshtml/`, file dates 2002 to 2010). Its item pages and diagrams match those recovered from the Wayback Machine. The author note and the 2004 online test file (`problems.dat`) come only from this copy; see [archive/original_site](../archive/original_site/README.md#the-authors-copy-december-2026).

The 2004 online test is not the ACT-II, the later adaptive version of the test described in:

Maris, G., & van der Maas, H. (2012). Speed-accuracy response models: Scoring rules based on response time and accuracy. *Psychometrika, 77*(4), 615–633. https://doi.org/10.1007/s11336-012-9288-y

## Software and data used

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
