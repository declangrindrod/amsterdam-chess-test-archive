# Data

*Part of the [Amsterdam Chess Test archive](../README.md). The items and keys are the work of van der Maas and Wagenmakers (2005); see [licence and rights](../README.md#licence-and-rights).*

Every item and key of the ACT, and a summary of every answer given in 1998, as CSV files (UTF-8, comma separated, one header row). [scripts/check_data.py](../scripts/check_data.py) checks the item files for consistency.

## Items and keys

One file per subtest. Moves are given from square to square (`d6-d8`) and in standard algebraic notation (`Rd8+`). Positions are in [FEN](https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation). Image paths are relative to the top of the repository.

| File | Rows | Columns |
| --- | --- | --- |
| [choose_a_move_items.csv](choose_a_move_items.csv) | 80 (forms A and B) | `form`, `item`, `block` (tactical, positional, endgame), `code` (the item code from the original files), `source` and `problem_number` (the problem book and its problem number; Wagenmakers for new items), `fen`, `solution`, `solution_san`, `accuracy_1998` (as printed in the original item files), `original_image`, `hd_image`, `original_image_source` |
| [recall_items.csv](recall_items.csv) | 18 | `item`, `position_code`, `fen`, `probe_square`, `correct_answer` and `correct_answer_code` (`wp` white pawn, `bk` black king and so on, or `empty`), `p_correct_1998`, `original_image`, `hd_image`, `original_image_source` |
| [predict_a_move_items.csv](predict_a_move_items.csv) | 42 | `item`, `phase` (opening, middlegame, endgame), `fen` (the position shown, White to move), `liss_move`, `hector_reply` (empty for item 42: Black resigned), `max_points` |
| [predict_a_move_scoring.csv](predict_a_move_scoring.csv) | 136 | `item`, `move`, `points` (1 to 5), `played_by_liss`. Every move that earns points; any other move scores 0. |
| [verbal_knowledge_items.csv](verbal_knowledge_items.csv) | 18 | `item`, `subscale`, `question` and `option_a` to `option_d` (English), the same with `_nl` (Dutch), `key_letter`, `key_number`, `p_correct_1998` |
| [motivation_items.csv](motivation_items.csv) | 30 | `item`, `statement` (English), `statement_nl` (Dutch), `subscale`, `direction` (indicative or contra-indicative), `reversed` (Yes if agreeing scores low) |

The verbal knowledge and motivation items are given in English and Dutch, the two languages the ACT was taken in, with the original spelling.

## Answers given in 1998: `responses_1998/`

Summaries of the 1998 data file `opennkweb.sav` (259 players), made with [scripts/summarise_1998_responses.py](../scripts/summarise_1998_responses.py). The data file itself is not included; it is available from the authors' archived site (see [docs/wayback_links.md](../docs/wayback_links.md)).

Each summary uses every player with an answer recorded for that item. `n_with_elo` and `mean_elo` cover the players in that group with an Elo rating (Dutch national rating for Dutch players, FIDE for others; 237 of 259 players have one). Response times are in seconds.

| File | One row per | Columns |
| --- | --- | --- |
| [item_summary.csv](responses_1998/item_summary.csv) | item, all subtests | `subtest`, `form`, `item`, `n_players`, `mean_score` (proportion correct; mean points for predict-a-move; mean score 1 to 5 for motivation), `mean_rt_s`, `r_with_elo` (correlation of the item score with Elo) |
| [choose_a_move_choices.csv](responses_1998/choose_a_move_choices.csv) | move chosen, per item | `form`, `item`, `move`, `move_san`, `correct`, `n_players`, `n_with_elo`, `mean_elo`, `mean_rt_s` |
| [predict_a_move_choices.csv](responses_1998/predict_a_move_choices.csv) | move chosen, per item | `item`, `move`, `move_san`, `points`, `n_players`, `n_with_elo`, `mean_elo`, `mean_rt_s` |
| [recall_answers.csv](responses_1998/recall_answers.csv) | answer given, per item | `item`, `answer_code`, `answer`, `correct`, `n_players`, `n_with_elo`, `mean_elo`, `mean_rt_s` |
| [verbal_knowledge_answers.csv](responses_1998/verbal_knowledge_answers.csv) | option chosen, per item | `item`, `answer_code` (1 to 4, or 5 for no answer within 15 s), `option`, `option_text`, `correct`, `n_players`, `n_with_elo`, `mean_elo`, `mean_rt_s` |
| [motivation_answers.csv](responses_1998/motivation_answers.csv) | answer given, per item | `item`, `score` (1 to 5 after reverse scoring; 0 for no answer), `box_ticked` (fully disagree to fully agree), `n_players`, `n_with_elo`, `mean_elo`, `mean_rt_s` |

Notes on the answers:

* In the choose-a-move and predict-a-move files, `none` means no move was made within the time limit. A move with an empty `move_san` was not legal in the position (for example a piece dropped off the board); it scored 0.
* In the recall file, `no answer` means no answer within 10 s and `too late` an answer after the time limit; both scored 0.
* The proportions correct match the 1998 figures printed in the original item files, except for three choose-a-move items that differ by 0.02 to 0.03 (A21, A22, B24); the item files were probably computed on a slightly different group of players.
