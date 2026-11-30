# Scripts

*Part of the [Amsterdam Chess Test archive](../README.md).*

Python scripts that check the data, draw the HD boards and summarise the 1998 answers. Run them from the repository's top folder.

```
pip install -r scripts/requirements.txt
```

| Script | What it does | Output |
| --- | --- | --- |
| [check_data.py](check_data.py) | Checks every position and key in [data/](../data): legal positions, legal solutions, recall answers on their probe squares, the predict-a-move game replayed move by move, the scoring list, the verbal key and the motivation keying. | A pass or a list of problems |
| [draw_boards.py](draw_boards.py) | Draws all 259 HD images (choose-a-move, recall positions, probe boards and answer screens, predict-a-move boards) from the data, as SVG and PNG. `--check` compares them with the images in the repository without writing. | `subtests/*/hd/` |
| [summarise_1998_responses.py](summarise_1998_responses.py) | Summarises every answer given in 1998, item by item, from the authors' data file `opennkweb.sav` (not included; see [docs/wayback_links.md](../docs/wayback_links.md)). | [data/responses_1998/](../data/responses_1998) |

```
python scripts/check_data.py
python scripts/draw_boards.py --check
python scripts/summarise_1998_responses.py path/to/opennkweb.sav
```

With the versions in [requirements.txt](requirements.txt), `draw_boards.py` reproduces every SVG in the repository byte for byte and every PNG pixel for pixel.

## Not included

Two earlier steps were done by hand or with one-off code that was not kept:

* **Reading the original images.** The pieces on each original diagram were read by sorting the occupied squares into piece shapes and colours, then checked by eye on a sample of boards. `check_data.py` repeats every check that was run on the result.
* **Cutting the recall figure.** The 18 recall boards in `subtests/5_recall/original/` were cut from the original composite figure in the same folder.
