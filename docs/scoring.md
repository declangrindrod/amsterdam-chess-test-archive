# Scoring and published results

*Part of the [Amsterdam Chess Test archive](../README.md).*

Every subtest has an accuracy total and a speed weighted total (CISRT). CISRT was reconstructed from the data and matches the stored totals exactly: each correct item adds the time left on the clock, so a fast correct answer counts more than a slow one, and a wrong answer adds nothing.

```latex
\text{CISRT} = \sum_{i} c_i \,(T - t_i)
```

Here c is 1 if item i is correct (for predict-a-move, if it earned any points) and 0 otherwise, T is the item time limit and t the response time. The motivation questionnaire has no CISRT.

| Subtest | Accuracy total (range) | Subscores | CISRT variable | T | α (paper) | r with Elo (paper) |
| --- | --- | --- | --- | --- | --- | --- |
| Choose-a-move A | CHOOSEA (0 to 40) | TACTA, POSA, ENDA | ARS | 30 s | .87 | .77 |
| Motivation | MOTIV (30 to 150) | SWIN, SNEG, SPOS and their halves | none | 10 s | .74 | .22 |
| Predict-a-move | PREDICT (0 to 92) | LISOPEN, LISMID, LISEND | LISRS | 30 s | .71 | .63 |
| Verbal knowledge | KNOWL (0 to 18) | KOPEN, KMID, KEND, KIMA | KNRS | 15 s | .67 | .55 |
| Recall | RECALL (0 to 18) | MEMRA, MEMHF, MEMLF and peripheral or central | MEMRS | 10 s | .66 | .51 |
| Choose-a-move B | CHOOSEB (0 to 40) | TACTB, POSB, ENDB | BRS | 30 s | .90 | .81 |

The data hold 259 players; the main selection variable ALLTESTS marks 234 of them. Elo is the Dutch national rating for Dutch players and FIDE for others. In the data the CISRT labels for choose-a-move A's positional and endgame scores are swapped (POSARS is labelled "end", ENDARS "pos"). Missing values are coded 99990 in the motivation subscales and 49995 in their halves.

Each subtest's own scoring rules and subscales are on its page in [subtests](../subtests).
