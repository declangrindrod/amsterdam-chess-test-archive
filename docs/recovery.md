# How the original images were recovered

*Part of the [Amsterdam Chess Test archive](../README.md).*

The ACT's web pages went offline years ago, and the test's diagrams were never published in one place. They were recovered in six steps.

1. **The LNIRT R package.** The starting point was the `AmsterdamChess` data set in the [LNIRT](https://CRAN.R-project.org/package=LNIRT) (see [sources](sources.md#software-and-data-used)) package on CRAN, which holds Elo ratings, accuracy and response times on 40 items for the 259 players. These answers match choose-a-move A in the 1998 data file exactly (10,240 of 10,240). The data set has no positions, but its documentation cites the 2005 paper, which led to the authors' own pages.
2. **The authors' pages.** Van der Maas hosted the ACT on two University of Amsterdam sites, an older one (`users.fmg.uva.nl/hvandermaas/chesshtml/`) and his Chess Psychology page (`hvandermaas.socsci.uva.nl`). Both survive only as Wayback Machine captures, the newer from April 2019. A crawl of those captures on 18 Nov 2026 recovered the recall figure, the full 1998 data file (`opennkweb.sav`) and 19 of the 40 choose-a-move A diagrams; the item pages, with their solutions and keys, were saved from the same captures.
3. **Choose-a-move B.** All 40 diagrams were recovered from a saved web archive copy of the archived form B item page.
4. **The other 21 choose-a-move A diagrams.** The saved form A page kept none of its images, so the 21 missing boards were first cut from a full page screenshot ([archive/screenshot_stopgap](../archive/screenshot_stopgap)). The Wayback Machine's file index (CDX API) then showed that every image in the page's folder had been captured in April 2019, though the normal search pages did not list them. On 30 Nov 2026 the 21 GIFs were fetched in their raw form and compared pixel by pixel with the screenshot crops: all 21 show the same position.
5. **Recall.** The 18 recall positions survive as one composite figure, which was cut into 18 boards.
6. **Predict-a-move.** A full listing of both sites in the file index confirmed that no images of these positions were ever published, since the web page drew its board with a script. The 42 positions were redrawn from the game score.

| Set | Items | Source | Recovered | Format |
| --- | --- | --- | --- | --- |
| Choose-a-move A | 13, 15 to 25, 27 to 30, 35 to 37 (19 items) | Crawl of the archived pages | 18 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move A | 1 to 12, 14, 26, 31 to 34, 38 to 40 (21 items) | Raw captures of 26 Apr 2019, found through the file index | 30 Nov 2026 | GIF, 258 x 258 px |
| Choose-a-move B | all 40 | Saved web archive copy of the form B item page | 30 Nov 2026 | GIF, 258 x 258 px |
| Recall | all 18 | Composite figure (`recall_files/image003.gif`), saved here as `recall_all_positions_original_figure.gif` | 18 Nov 2026 | GIF figure, 1033 x 1428 px; boards saved as 256 px PNG |

## Details

### How the 21 missing form A diagrams were found

1. The saved form A page (opgainfo1.webarchive) kept none of the diagrams, only the Wayback Machine's toolbar images. The page versions zip holds page text only, and the 10 loose form A GIFs in from_Chess_site duplicate ones already in the zip.
2. As a stopgap, the 21 missing boards were cut from Declan's full page screenshot (opgainfo1.png) at 514 × 514 px. These crops are kept in [archive/screenshot_stopgap/crops](../archive/screenshot_stopgap/crops), with the screenshot itself.
3. The Wayback Machine's normal search pages did not list the image files. Its file index (the CDX API) did: every file in the folder Chess_Psychology_files/opgainfo_files on hvandermaas.socsci.uva.nl was captured between 26 and 28 Apr 2019, including all 40 diagram GIFs.
4. The 21 GIFs were fetched in one request from the captures of 26 Apr 2019, using the raw file form of each address (the id_ suffix after the timestamp, which returns the file without the Wayback toolbar).
5. Each downloaded GIF was compared pixel by pixel with its screenshot crop. All 21 show the same position, with differences only at the level of resizing (1.5% to 9% of pixels, the same range as for the 19 GIFs that already survived).

Request address used, with nnn = 3 × item number:

```
https://web.archive.org/web/<timestamp>id_/http://hvandermaas.socsci.uva.nl/Homepage_Han_van_der_Maas/Chess_Psychology_files/opgainfo_files/imagennn.gif
```

File index used to find them:

```
https://web.archive.org/cdx/search/cdx?url=hvandermaas.socsci.uva.nl/Homepage_Han_van_der_Maas/Chess_Psychology_files/opgainfo_files/&matchType=prefix&output=txt&collapse=urlkey
```

The item page itself (opgainfo.htm) links item n to image number 3n. The folder also holds .pct files (Word's own copies of the pictures) and odd numbered GIFs (image001, image004 and so on); these duplicate the diagrams and were not needed. The Wayback Machine asked Declan to approve every request; "Always allow" is not saved for that site.

### The predict-a-move boards

No original images of the 42 predict-a-move positions exist on either archived site: the web page drew its board with a script from the game's move list, and the test program's own screens were never published. A full listing of both sites in the Wayback Machine file index on 30 Nov 2026 confirmed this, and also found no original recall answer screens or practice items.

The 42 positions were therefore redrawn from the game score (Liss vs Hector, 1996) in the same HD style, in [subtests/3_predict_a_move/hd](../subtests/3_predict_a_move/hd). Each item has three boards: the position shown to the player (P01_item and so on), the board after Liss's move, and the board after Hector's reply, each with the last move highlighted. Item 42 has no reply board, because Black resigned. The positions and moves are listed in [data/predict_a_move_items.csv](../data/predict_a_move_items.csv).

## Transcription and checks

Pieces were read from each original image (yellow pieces are White, grey are Black) and converted to FEN, then checked by eye on a sample of boards. In addition:

* every choose-a-move solution is a legal move for White in its transcribed position (80 of 80);
* every board has exactly one king per side, and no side not to move is in check;
* every recall probe square holds the answer given in the original `recall.htm` (18 of 18);
* every scoring key agrees with the 1998 data file (`opennkweb.sav`).

Item A31 (c7 to c8) is a pawn promotion and the item code does not name the piece; a queen is assumed.

## The HD redraws

Each position was redrawn with python-chess (open source) as a vector SVG and a 2000 px PNG, keeping the ACT's original light and dark blue squares and adding board coordinates. Recall items have three images: the position; the blank answer board with the probe square marked by a black circle, as the paper describes; and the full answer screen, which shows the 12 piece types to the right of the board, one row per colour (black above, white below, each in the order king, queen, rook, bishop, knight, pawn), with a square labelled Empty underneath. No original of the answer screen survives. The paper says only that players chose from a list of chess pieces, including a symbol for an empty square, shown to the right of the diagram; the 1998 data show every piece type and empty were chosen. This layout and the Empty label are Declan's choices (30 Nov 2026), consistent with that description.
