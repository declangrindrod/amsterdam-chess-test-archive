# The original Amsterdam Chess Test (ACT): complete task reference

Compiled by Declan Grindrod (University of Melbourne), 30 Nov 2026. The Amsterdam Chess Test and all its materials are the work of Han L. J. van der Maas and Eric-Jan Wagenmakers; see [Credit and citation](../README.md#credit-and-citation) in the README.

## About the ACT

The Amsterdam Chess Test (ACT) is a computer test of chess skill with six subtests, taking about one hour. It was given to 259 players at the 1998 Dutch open championship in Dieren (van der Maas and Wagenmakers, 2005). This document records every task as it was actually run: item content, timing, solutions and scoring.

Before the tests, players answered general questions: name, sex, age, rating, nationality, hours of practice per week, rated games in the last year and computer experience. All tasks were answered with the mouse, in Dutch or English.

| Order | Subtest | Items | Time per item | Answer | Scoring |
| --- | --- | --- | --- | --- | --- |
| 1 | Choose-a-move A | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | Drag the best move for White | 1 = best move, 0 = any other |
| 2 | Motivation questionnaire | 30 (3 traits of 10) | 10 s | 5-point agreement scale | 1 to 5, contraindicative items reversed |
| 3 | Predict-a-move | 42 (12 opening, 17 middlegame, 13 endgame) | 30 s | Drag the move White should play in a grandmaster game | 0 to 5 points per move |
| 4 | Verbal knowledge | 18 (5 opening, 5 middlegame, 5 endgame, 3 imagery) | 15 s | Pick 1 of 4 options | 1 = correct, 0 = wrong |
| 5 | Recall | 18 | 10 s view, 2 s blank, 10 s answer | Pick the piece that stood on a marked square | 1 = correct, 0 = wrong |
| 6 | Choose-a-move B | 40 (20 tactical, 10 positional, 10 endgame) | 30 s | Drag the best move for White | 1 = best move, 0 = any other |

The order was chosen to mix test formats, because pilot testing showed that choose-a-move and predict-a-move were mentally demanding.

Where the details come from. Procedures and timings are from the published paper. Item content, solutions and keys are from the item files on van der Maas's chess psychology page, archived by the Wayback Machine in 2019 and saved in Desktop/Project3_Chess. Every key was checked against the 1998 data file (opennkweb.sav), and they agree exactly. The paper's text says the verbal test had 15 questions; the item files, the data and the paper's own table all show 18.

## 1. Choose-a-move A

Task. Each item is a chess diagram with White to move. The player drags the best move for White within 30 s; a clock under the board shows the time left. Every item was chosen so that one move is clearly better than all others. After each answer the screen shows the response time and the move registered for 2 s, then the next item. No feedback on correctness is given.

Structure. 40 items in three blocks: 20 tactical, 10 positional, 10 endgame, with difficulty rising within each block. Three easy practice items came first to teach the format.

Scoring. 1 point for the solution move; 0 for any other move, an illegal move or no move within 30 s. Total 0 to 40, with subscores for tactical (items 1 to 20), positional (21 to 30) and endgame (31 to 40). A speed weighted score (CISRT) was also computed; see the scoring summary.

Items. The code gives the source, its problem number, "w" for White to move, and the solution from square to square. Positions are diagram images in the archived item file (opgainfo.htm); their FENs are in [data/ACT_positions_FEN.csv](../data/ACT_positions_FEN.csv). Every solution matches the move scored 1 in the 1998 data. Accuracy is the proportion correct in 1998, as given in the item file.

| Item | Block | Code | Source | Solution | Accuracy 1998 |
| --- | --- | --- | --- | --- | --- |
| 1 | Tactical | ej1wb1-b7 | Wagenmakers (new item), no. 1 | b1-b7 | .94 |
| 2 | Tactical | ej3we4-d6 | Wagenmakers (new item), no. 3 | e4-d6 | .95 |
| 3 | Tactical | bl193wc4-f7 | Bloch (1994), no. 193 | c4-f7 | .93 |
| 4 | Tactical | bl373we1-h1 | Bloch (1994), no. 373 | e1-h1 | .74 |
| 5 | Tactical | bl805wg1-g8 | Bloch (1994), no. 805 | g1-g8 | .90 |
| 6 | Tactical | bl14we1-e5 | Bloch (1994), no. 14 | e1-e5 | .71 |
| 7 | Tactical | bl455wg7-h7 | Bloch (1994), no. 455 | g7-h7 | .70 |
| 8 | Tactical | bl201wc5-c6 | Bloch (1994), no. 201 | c5-c6 | .54 |
| 9 | Tactical | bl306wd4-e4 | Bloch (1994), no. 306 | d4-e4 | .50 |
| 10 | Tactical | bl807wd4-h8 | Bloch (1994), no. 807 | d4-h8 | .38 |
| 11 | Tactical | bl25wf6-f7 | Bloch (1994), no. 25 | f6-f7 | .63 |
| 12 | Tactical | bl524wd6-d8 | Bloch (1994), no. 524 | d6-d8 | .26 |
| 13 | Tactical | bl617wg3-g7 | Bloch (1994), no. 617 | g3-g7 | .46 |
| 14 | Tactical | bl29wb7-e7 | Bloch (1994), no. 29 | b7-e7 | .35 |
| 15 | Tactical | bl237wh6-h4 | Bloch (1994), no. 237 | h6-h4 | .09 |
| 16 | Tactical | bl407wh5-g6 | Bloch (1994), no. 407 | h5-g6 | .19 |
| 17 | Tactical | bl538wb5-e8 | Bloch (1994), no. 538 | b5-e8 | .38 |
| 18 | Tactical | bl113wa2-a6 | Bloch (1994), no. 113 | a2-a6 | .15 |
| 19 | Tactical | bl414wg5-d2 | Bloch (1994), no. 414 | g5-d2 | .09 |
| 20 | Tactical | bl526wc5-e4 | Bloch (1994), no. 526 | c5-e4 | .22 |
| 21 | Positional | S69wa2-a4 | Suetin (1976), no. 69 | a2-a4 | .94 |
| 22 | Positional | ej6wc1-a3 | Wagenmakers (new item), no. 6 | c1-a3 | .41 |
| 23 | Positional | ej2wb5-c6 | Wagenmakers (new item), no. 2 | b5-c6 | .74 |
| 24 | Positional | E27wb2-b4 | Euwe, no. 27 | b2-b4 | .23 |
| 25 | Positional | S13wg2-f1 | Suetin (1976), no. 13 | g2-f1 | .20 |
| 26 | Positional | S49wf2-g1 | Suetin (1976), no. 49 | f2-g1 | .15 |
| 27 | Positional | E45wd1-d5 | Euwe, no. 45 | d1-d5 | .18 |
| 28 | Positional | S102wf3-e4 | Suetin (1976), no. 102 | f3-e4 | .24 |
| 29 | Positional | S25wg2-f3 | Suetin (1976), no. 25 | g2-f3 | .06 |
| 30 | Positional | S261we2-e3 | Suetin (1976), no. 261 | e2-e3 | .04 |
| 31 | Endgame | ej5wc7-c8 | Wagenmakers (new item), no. 5 | c7-c8 | .98 |
| 32 | Endgame | ej2wc2-c4 | Wagenmakers (new item), no. 2 | c2-c4 | .88 |
| 33 | Endgame | ej4wc6-b4 | Wagenmakers (new item), no. 4 | c6-b4 | .89 |
| 34 | Endgame | po171wd6-e5 | Portisch and Sárközy (1986), no. 171 | d6-e5 | .77 |
| 35 | Endgame | po55wa5-a6 | Portisch and Sárközy (1986), no. 55 | a5-a6 | .53 |
| 36 | Endgame | po386wc2-b2 | Portisch and Sárközy (1986), no. 386 | c2-b2 | .15 |
| 37 | Endgame | po551wf8-g6 | Portisch and Sárközy (1986), no. 551 | f8-g6 | .18 |
| 38 | Endgame | po313wh8-h3 | Portisch and Sárközy (1986), no. 313 | h8-h3 | .39 |
| 39 | Endgame | po252we8-g7 | Portisch and Sárközy (1986), no. 252 | e8-g7 | .23 |
| 40 | Endgame | po167wf4-g3 | Portisch and Sárközy (1986), no. 167 | f4-g3 | .28 |

## 2. Motivation questionnaire

Task. 30 statements about how the player feels and behaves during games, one per screen. The player clicks one of five boxes: fully agree, agree, neutral, disagree, fully disagree. Each item has a 10 s limit; an unanswered item scores 0 in the item data. The authors called the construct fighting spirit ("schaakspirit"), measured as three traits of 10 items each, presented in rotation: items 1, 4, 7 and so on measure will to win; 2, 5, 8 negative fear of failure; 3, 6, 9 positive fear of failure.

Scoring. Fully agree = 5 down to fully disagree = 1. Items coded 5 in the original item file ("code 5 needs rescoring") are reversed, so fully agree = 1. Higher totals mean more fighting spirit. Totals: MOTIV (30 items, 30 to 150) and SWIN, SNEG, SPOS (10 items each, 10 to 50), each split into 5 indicative and 5 contra-indicative items. Indicative means agreeing signals the trait. For negative fear of failure the indicative items are the reversed ones, so a high SNEG means little negative fear.

How this was checked. Item membership and direction were recovered from the 1998 data: every subscale and half subscale equals the sum of the listed items exactly for all 108 complete cases. Where items were skipped, the stored subscale totals are adjusted by an undocumented rule. Item text is reproduced as in the English item file, including its errors.

| Item | Statement | Subscale | Direction | Reversed |
| --- | --- | --- | --- | --- |
| 1 | I am a good loser when I am playing a training match. | Will to win | Contra-indicative | Yes |
| 2 | In a difficult game against a very strong player, I often feel discouraged. | Negative fear of failure | Indicative | Yes |
| 3 | When I have plenty of time in a good position, my concentration decreases. | Positive fear of failure | Contra-indicative | Yes |
| 4 | I like choosing risky continuations, even against strong players. | Will to win | Indicative | No |
| 5 | When I feel discouraged during a game, I try not to let my mood influence my play. | Negative fear of failure | Contra-indicative | No |
| 6 | When I notice that I am worried about my game, I stimulate myself to concentrate better. | Positive fear of failure | Indicative | No |
| 7 | When I have a lost position in a game, I find it difficult to resign. | Will to win | Indicative | No |
| 8 | In a difficult position I try to suppress thoughts about losing the game. | Negative fear of failure | Contra-indicative | No |
| 9 | I can concentrate very well during time trouble. | Positive fear of failure | Indicative | No |
| 10 | In a difficult ending I tend to offer draw. | Will to win | Contra-indicative | Yes |
| 11 | In a lost position I have difficulty concentrating. | Negative fear of failure | Indicative | Yes |
| 12 | At decisive moments in the game I hardly improve my play due to the tension I feel. | Positive fear of failure | Contra-indicative | Yes |
| 13 | In a hopeless position against a strong opponent, I find it difficult to continue playing. | Will to win | Contra-indicative | Yes |
| 14 | During a game against a stronger opponent, it is hard for me to find good continuations. | Negative fear of failure | Indicative | Yes |
| 15 | In apparently hopeless situations I often find great moves. | Positive fear of failure | Indicative | No |
| 16 | Even when I am losing, I still try to look for a win. | Will to win | Indicative | No |
| 17 | When I am stressed during a game I still manage to analyze calmly. | Negative fear of failure | Contra-indicative | No |
| 18 | When I am very calm while playing a game I do not get any remarkable results. | Positive fear of failure | Contra-indicative | Yes |
| 19 | I do not like to make my opponent lose in a humiliating way. | Will to win | Contra-indicative | Yes |
| 20 | During a game I usually am so nervous that I can not make any clear analyses. | Negative fear of failure | Indicative | Yes |
| 21 | When I am very tense at a decisive moments in the game I can assess the position very well. | Positive fear of failure | Indicative | No |
| 22 | When I think I have winning chances, I do not avoid time trouble. | Will to win | Indicative | No |
| 23 | When I make a mistake during a game I try to calm down as to prevent my game from being influenced by it. | Negative fear of failure | Contra-indicative | No |
| 24 | Due to the tension of critical moments, my achievements barely improve. | Positive fear of failure | Contra-indicative | Yes |
| 25 | Overpowering my opponent makes me feel good. | Will to win | Indicative | No |
| 26 | During a game I try to keep thinking about the importance of the result to a minimum. | Negative fear of failure | Contra-indicative | No |
| 27 | When I am stressed, the quality of my play hardly improves. | Positive fear of failure | Contra-indicative | Yes |
| 28 | Chess is only about elegant moments in the game. | Will to win | Contra-indicative | Yes |
| 29 | During difficult games I worry so much about my opponents plans, that I barely consider my own possibilties. | Negative fear of failure | Indicative | Yes |
| 30 | The tension of a difficult match inspires me to play very well. | Positive fear of failure | Indicative | No |

## 3. Predict-a-move

Task. The player replays a full grandmaster game from White's side. Each of the 42 items shows the position before one of White's moves; the player drags the move they think White played, within 30 s. After each answer, the move actually played and Black's reply are shown on the board, then the next item follows. The game was Liss vs Hector, Politiken Cup (Copenhagen Open), round 5, 1996, Ruy Lopez closed (C88), 1-0. Players were also asked whether they knew the game (variable KNOWLISS), which is not part of the score.

Structure. 42 items: opening (1 to 12), middlegame (13 to 29), endgame (30 to 42).

Scoring. Moves were scored 0 to 5 by the authors' judgement of quality, not only by whether they matched the game. On items 9, 10, 23, 24 and 33 another move earns as much as or more than Liss's move. 136 moves earn points; every other move, an illegal move or no move scores 0. Maximum 92: opening 19, middlegame 45, endgame 28. The key below is the original scoring list (liss.htm) and agrees exactly with the 1998 data. FENs for all 42 positions are in [data/predict_a_move_positions.csv](../data/predict_a_move_positions.csv).

| Item | Phase | Liss played | Hector replied | Moves that score (points) | Max |
| --- | --- | --- | --- | --- | --- |
| 1 | Opening | e4 | e5 | Nc3 1, b3 1, b4 1, c4 1, d4 1, e4 1, f4 1, Nf3 1, g3 1, g4 1 | 1 |
| 2 | Opening | Nf3 | Nc6 | Nc3 1, b3 1, d4 1, Bb5 1, Bc4 1, Be2 1, f4 1, Nf3 1, g3 1 | 1 |
| 3 | Opening | Bb5 | a6 | Nc3 1, d4 1, Bb5 1, Bc4 1 | 1 |
| 4 | Opening | Ba4 | Nf6 | Ba4 1, Bxc6 1 | 1 |
| 5 | Opening | O-O | Be7 | O-O 2, Bxc6 1, Nc3 1, c3 1, Qe2 1, d3 1 | 2 |
| 6 | Opening | Re1 | b5 | Re1 2, Bxc6 1, Nc3 1, c3 1, d3 1 | 2 |
| 7 | Opening | Bb3 | Bb7 | Bb3 1 | 1 |
| 8 | Opening | c3 | d5 | c3 2, a4 1, Nc3 1, d3 1 | 2 |
| 9 | Opening | exd5 | Nxd5 | d4 2, exd5 1 | 2 |
| 10 | Opening | d4 | exd4 | d4 2, Nxe5 2, a4 1 | 2 |
| 11 | Opening | cxd4 | O-O | cxd4 2, a4 1, Nxd4 1 | 2 |
| 12 | Opening | Nc3 | Ncb4 | Nc3 2, a4 1, Nbd2 1 | 2 |
| 13 | Middlegame | a4 | bxa4 | a4 3, Ne4 2, a3 1, Ne5 1 | 3 |
| 14 | Middlegame | Rxa4 | Qd6 | Rxa4 2, Nxa4 1 | 2 |
| 15 | Middlegame | Ne5 | Rad8 | Ne5 3, Bg5 2, Ne4 2 | 3 |
| 16 | Middlegame | Qh5 | Qb6 | Qh5 4, Ne4 1 | 4 |
| 17 | Middlegame | Be3 | c5 | Be3 4, Nc4 1 | 4 |
| 18 | Middlegame | dxc5 | Bxc5 | dxc5 2, Nc4 1 | 2 |
| 19 | Middlegame | Bxc5 | Qxc5 | Bxc5 1, Nc4 1 | 1 |
| 20 | Middlegame | Ne4 | Qb6 | Ne4 4, Rd1 2 | 4 |
| 21 | Middlegame | Ng5 | h6 | Ng5 2, Raa1 1 | 2 |
| 22 | Middlegame | Ngxf7 | Rd6 | Ngxf7 2 | 2 |
| 23 | Middlegame | Nc4 | Re6 | Rf1 4, Nc4 2, Qh4 1 | 4 |
| 24 | Middlegame | Rf1 | Qd4 | Raa1 2, Rf1 2, Qd1 2, Re2 1, Re5 1, Rxe6 1 | 2 |
| 25 | Middlegame | Ncd6 | Nf4 | Ncd6 3, Rxb4 2, Nce5 2, Nfe5 1 | 3 |
| 26 | Middlegame | Nxh6+ | Kh7 | Nxh6+ 5, Nf5 3, Qf5 3 | 5 |
| 27 | Middlegame | Nhf5+ | Nxh5 | Nhf5+ 2 | 2 |
| 28 | Middlegame | Nxd4 | Rxd6 | Nxd4 1 | 1 |
| 29 | Middlegame | Rxb4 | Ba8 | Rxb4 1 | 1 |
| 30 | Endgame | Ne6 | Rf6 | Ne6 3, Re1 2, g3 2, Bc2+ 1, Nc2 1, Ra1 1, Rd1 1, f3 1 | 3 |
| 31 | Endgame | Rh4 | g6 | Rh4 3, Rb8 2, Re1 2, g4 2, Bc2+ 1, Nc5 1, Nc7 1, Ng5+ 1 | 3 |
| 32 | Endgame | g4 | Rb6 | g4 2, Re1 1 | 2 |
| 33 | Endgame | Bc4 | Rbxe6 | Rh3 2, Bc4 1, Nc5 1 | 2 |
| 34 | Endgame | Bxe6 | Rxe6 | Bxe6 1 | 1 |
| 35 | Endgame | gxh5 | g5 | f4 2, gxh5 1 | 2 |
| 36 | Endgame | Rg4 | Kh6 | Rg4 2, Ra4 1, Rb4 1, Rc4 1, Rd4 1, Rh3 1 | 2 |
| 37 | Endgame | f4 | Kxh5 | f4 3, h4 1 | 3 |
| 38 | Endgame | Rxg5+ | Kh4 | Rxg5+ 1 | 1 |
| 39 | Endgame | Rg8 | Bb7 | Rg8 3, f5 2, Rg3 1, Rg7 1 | 3 |
| 40 | Endgame | f5 | Rf6 | f5 2 | 2 |
| 41 | Endgame | Rg6 | Rf8 | Rg6 2, Rf4+ 1 | 2 |
| 42 | Endgame | f6 | (Black resigns) | f6 2, Rf4+ 1, Rg7 1 | 2 |

## 4. Verbal knowledge

Task. 18 multiple choice questions about chess knowledge, each with four options, answered with the mouse within 15 s. No board is shown; the three imagery questions (16 to 18) must be solved in the head.

Structure. Questions rotate through opening, middlegame and endgame (items 1 to 15), then three imagery items.

| Subscale | Items |
| --- | --- |
| Opening (KOPEN) | 1, 4, 7, 10, 13 |
| Middlegame (KMID) | 2, 5, 8, 11, 14 |
| Endgame (KEND) | 3, 6, 9, 12, 15 |
| Imagery (KIMA) | 16, 17, 18 |

Scoring. 1 for the keyed option, 0 for any other option or no answer within 15 s (answer code 5 in the data). Total 0 to 18. Key (option number per item): 1, 1, 1, 3, 2, 4, 2, 4, 2, 3, 2, 4, 2, 3, 3, 2, 2, 1. The key is printed at the end of both the English and Dutch item files and matches the data exactly. Text is verbatim from the English file, original spelling kept; correct option in bold.

| Item | Question | a | b | c | d | p correct 1998 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | One usually develops the ... first | Knights | Bishops | Rooks | Queen | .94 |
| 2 | In the middle game a passed center-pawn should be blocked by | a knight | a rook | a king | a queen | .85 |
| 3 | In a white KP versus black K ending, the white king is preferably placed | in front of the pawn | behind the pawn | seperated from the pawn by 2 squares | next to the pawn | .79 |
| 4 | One of blacks main problems in the Queens Gambit Declined, Orthodox Defense, is how to | survive whites attack | avoid losing control of the center | develop his white squared bishop | avoid double pawns | .59 |
| 5 | I open up the center when | I control the center | I have the pair of bishops | I havent castled yet | I control the light squares | .62 |
| 6 | In a rook ending with a passed pawn, the defending player should usually place his (her) rook | in the smaller part | in the larger part | in front of the pawn | behind the pawn | .49 |
| 7 | In which opening white will often castle queenside ? | French | Sicilian | Ruy Lopez | Polish | .74 |
| 8 | Generally, the best way to answer a wing attack is to | counterattack on the same wing | defend on the attacked wing | counterattack on the opposite wing | counterattack in the center | .60 |
| 9 | The ending of KBB versus KN is known as | theoretically drawn | won for KBB | only won for KBB if the K of KN is in a corner | only won for KBB if the N is far away of the K | .36 |
| 10 | In the Von Schara-Hennig Gambit | white sacrifices a pawn | white sacrifices a piece | black sacrifices a pawn | black sacrifices a piece | .39 |
| 11 | When white is an exchange up, what is meant by exchange ? | The difference between two minor pieces and a rook | The difference between a rook and a minor piece | The pair of bishops | The difference between a queen and a rook with a minor piece | .91 |
| 12 | Which of the following is the best defensive setup for the knights in a KNN versus KQ ending (no pawns) ? | no setup in particular, the queen wins against any setup | no setup in particular, the knights draw with nearly every setup | the knights should be mutually defending each other | the knights should be placed side-by-side with the king defending them | .36 |
| 13 | In which opening it is possible for white to get the largest pawn front (connected pawns on the fourth rank) ? | Marshall | Cochrane | Grunfeld | Kings Gambit | .15 |
| 14 | In the battle of a rook versus a minor piece and 2 pawns, the rook has the advantage if | the rook is active | the extra pawns have not yet advanced to the fifth rank | the extra pawns are on different wings | the ending approaches | .39 |
| 15 | The ending KQ versus KBN is known as | won for KQ | drawn | in exceptional cases a draw | in exceptional cases won by KQ | .24 |
| 16 | The bishop on h7 captures the knight on c3 | Possible | Not possible | Depends | I do not know | .77 |
| 17 | How many moves do you need at least to play the knight f6 to a1 ? | 3 | 4 | 5 | 6 | .41 |
| 18 | What is the maximum amount of squares that the bishop can cover ? | 13 | 14 | 15 | 16 | .26 |

The paper's text says this test had 15 questions; its own table, the data and both item files have 18.

## 5. Recall

Task. A cued recall test. A position is shown for 10 s, followed by a 2 s blank board. Then one square is marked on the empty board and the player has 10 s to indicate what stood there: one of the 12 piece types (white or black king, queen, rook, bishop, knight, pawn) or empty.

Structure. 18 positions, one probe square each, in the fixed order below.

Scoring. 1 if the answer matches the piece on the probe square (or empty), 0 otherwise. No answer within 10 s is recorded as "miss" (a few answers are recorded as "late") and scores 0. Total 0 to 18 (RECALL). Each correct answer below matches the only answer scored 1 in the 1998 data.

Items. Order, codes, squares and answers are from recall.htm ("Order of presentation (+square + correct response) in the ACT"). Positions are diagram images in the archive; their FENs are in [data/ACT_positions_FEN.csv](../data/ACT_positions_FEN.csv). The codes give the number of pieces (016 = 0 to 16, 1724 = 17 to 24, 2532 = 25 to 32) and the position type, as labelled in the archived recall figure. Answer codes: w or b for colour, then k, q, r, b, n, p for the piece.

| Item | Position code | Probe square | Correct answer | p correct 1998 |
| --- | --- | --- | --- | --- |
| 1 | 016nr | d7 | Empty | .58 |
| 2 | 016lfnr | h3 | White bishop | .30 |
| 3 | cent2 | d6 | Empty | .74 |
| 4 | r11 | g7 | Black pawn | .55 |
| 5 | 016lfr | e8 | Black bishop | .28 |
| 6 | 1724nr | h3 | White pawn | .75 |
| 7 | gr15 | c8 | Black rook | .69 |
| 8 | r21 | h3 | White pawn | .78 |
| 9 | r31 | g6 | White king | .16 |
| 10 | 1724r | c4 | White pawn | .43 |
| 11 | 1724lf | b1 | White rook | .68 |
| 12 | 2532r | e4 | Black queen | .50 |
| 13 | r41 | b7 | Black king | .50 |
| 14 | gr10 | a5 | Black queen | .58 |
| 15 | ninoa | c3 | White knight | .85 |
| 16 | r51 | g2 | Empty | .30 |
| 17 | pc54 | g6 | Black knight | .62 |
| 18 | r61 | g2 | Empty | .31 |

In the data, recall breaks the naming used by the other tasks: MEM1 to MEM18 hold the scores and MEMS1 to MEMS18 the answers given.

Recall subscales. The data split the 18 items by position type and by where the probe square lies. Membership was recovered from the data (each subscale equals the sum of its items exactly). The "r" codes are the random positions.

| Position type | Peripheral probe | Central probe | Total |
| --- | --- | --- | --- |
| Random (MEMRA) | 4, 13, 16 (MEMRP) | 8, 9, 18 (MEMRC) | 6 items |
| High frequency (MEMHF) | 1, 6, 17 (MEMHP) | 3, 10, 15 (MEMHC) | 6 items |
| Low frequency (MEMLF) | 5, 7, 14 (MEMLP) | 2, 11, 12 (MEMLC) | 6 items |

High and low frequency together form the non-random score MEMNR (12 items).

## 6. Choose-a-move B

Task. Identical in format to choose-a-move A, with 40 new positions: White to move, drag the best move within 30 s, response time and registered move shown for 2 s, no correctness feedback. It closes the test so that the two forms can be compared.

Structure. 40 items: 20 tactical, 10 positional, 10 endgame, difficulty rising within each block.

Scoring. 1 for the solution move, 0 otherwise; total 0 to 40 (CHOOSEB), with tactical, positional and endgame subscores.

Items. From the archived item file for form B. Every solution matches the move scored 1 in the 1998 data. Items 29 and 30 come from different Suetin problems with the same solution move.

| Item | Block | Code | Source | Solution | Accuracy 1998 |
| --- | --- | --- | --- | --- | --- |
| 1 | Tactical | ej2wc3-e5 | Wagenmakers (new item), no. 2 | c3-e5 | .96 |
| 2 | Tactical | ej4wb6-a7 | Wagenmakers (new item), no. 4 | b6-a7 | .94 |
| 3 | Tactical | bl454wc2-h7 | Bloch (1994), no. 454 | c2-h7 | .82 |
| 4 | Tactical | bl523wf7-f6 | Bloch (1994), no. 523 | f7-f6 | .88 |
| 5 | Tactical | bl71wa7-e7 | Bloch (1994), no. 71 | a7-e7 | .89 |
| 6 | Tactical | bl194wb4-d6 | Bloch (1994), no. 194 | b4-d6 | .75 |
| 7 | Tactical | bl511we4-f6 | Bloch (1994), no. 511 | e4-f6 | .75 |
| 8 | Tactical | bl375wh4-h5 | Bloch (1994), no. 375 | h4-h5 | .67 |
| 9 | Tactical | bl457we7-d7 | Bloch (1994), no. 457 | e7-d7 | .42 |
| 10 | Tactical | bl608wd5-f6 | Bloch (1994), no. 608 | d5-f6 | .68 |
| 11 | Tactical | bl210wd3-d8 | Bloch (1994), no. 210 | d3-d8 | .52 |
| 12 | Tactical | bl315wd2-d5 | Bloch (1994), no. 315 | d2-d5 | .41 |
| 13 | Tactical | bl812wh1-h8 | Bloch (1994), no. 812 | h1-h8 | .53 |
| 14 | Tactical | bl104wc7-b7 | Bloch (1994), no. 104 | c7-b7 | .40 |
| 15 | Tactical | bl463we6-f5 | Bloch (1994), no. 463 | e6-f5 | .62 |
| 16 | Tactical | bl619wd3-g6 | Bloch (1994), no. 619 | d3-g6 | .20 |
| 17 | Tactical | bl217wb6-c6 | Bloch (1994), no. 217 | b6-c6 | .33 |
| 18 | Tactical | bl320wa7-g7 | Bloch (1994), no. 320 | a7-g7 | .28 |
| 19 | Tactical | bl664wd4-e6 | Bloch (1994), no. 664 | d4-e6 | .32 |
| 20 | Tactical | bl824wa2-a4 | Bloch (1994), no. 824 | a2-a4 | .08 |
| 21 | Positional | ej5wg5-f6 | Wagenmakers (new item), no. 5 | g5-f6 | .91 |
| 22 | Positional | ej7wd4-d5 | Wagenmakers (new item), no. 7 | d4-d5 | .75 |
| 23 | Positional | E5wf1-e1 | Euwe, no. 5 | f1-e1 | .71 |
| 24 | Positional | E2wa1-d1 | Euwe, no. 2 | a1-d1 | .20 |
| 25 | Positional | ej3wa4-d7 | Wagenmakers (new item), no. 3 | a4-d7 | .68 |
| 26 | Positional | S172wh2-h4 | Suetin (1976), no. 172 | h2-h4 | .19 |
| 27 | Positional | S156wa4-a5 | Suetin (1976), no. 156 | a4-a5 | .08 |
| 28 | Positional | S237wb1-b4 | Suetin (1976), no. 237 | b1-b4 | .23 |
| 29 | Positional | S162wc4-c5 | Suetin (1976), no. 162 | c4-c5 | .38 |
| 30 | Positional | S165wc4-c5 | Suetin (1976), no. 165 | c4-c5 | .12 |
| 31 | Endgame | ej6wd7-d8 | Wagenmakers (new item), no. 6 | d7-d8 | .98 |
| 32 | Endgame | ej3we3-a3 | Wagenmakers (new item), no. 3 | e3-a3 | .94 |
| 33 | Endgame | po22wh3-h2 | Portisch and Sárközy (1986), no. 22 | h3-h2 | .83 |
| 34 | Endgame | po280wf6-f5 | Portisch and Sárközy (1986), no. 280 | f6-f5 | .26 |
| 35 | Endgame | po8we4-e5 | Portisch and Sárközy (1986), no. 8 | e4-e5 | .38 |
| 36 | Endgame | po172wc4-d5 | Portisch and Sárközy (1986), no. 172 | c4-d5 | .37 |
| 37 | Endgame | po13wg2-h1 | Portisch and Sárközy (1986), no. 13 | g2-h1 | .09 |
| 38 | Endgame | po187wh3-g2 | Portisch and Sárközy (1986), no. 187 | h3-g2 | .17 |
| 39 | Endgame | po12wc2-b1 | Portisch and Sárközy (1986), no. 12 | c2-b1 | .27 |
| 40 | Endgame | po287wd1-d2 | Portisch and Sárközy (1986), no. 287 | d1-d2 | .19 |

## Scoring summary and published results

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

## Recovering the original diagrams (archive log)

All 98 position diagrams used in the ACT are now recovered as original images: 40 for choose-a-move A, 40 for choose-a-move B and 18 for recall. Each position has been transcribed to FEN and redrawn in high resolution. Everything is in this repository, under [images](../images) and [data](../data).

### Where each set of originals came from

| Set | Items | Original source | File type |
| --- | --- | --- | --- |
| Choose-a-move A | 13, 15 to 25, 27 to 30, 35 to 37 (19 items) | ACT_wayback_all.zip in Desktop/Project3_Chess/from_Chess_site, downloaded from the Wayback Machine on 18 Nov 2026 | GIF, 258 × 258 px |
| Choose-a-move A | 1 to 12, 14, 26, 31 to 34, 38 to 40 (21 items) | Wayback Machine captures of 26 Apr 2019, downloaded on 30 Nov 2026 through the built-in browser | GIF, 258 × 258 px |
| Choose-a-move B | all 40 | WaybackMachine/1.webarchive (Declan's saved copy of the form B item page) | GIF, 258 × 258 px |
| Recall | all 18 | One composite figure, recall_files/image003.gif in ACT_wayback_all.zip, cut into 18 boards | GIF, 1033 × 1428 px; boards about 256 px |

### How the 21 missing form A diagrams were found

1. The saved form A page (opgainfo1.webarchive) kept none of the diagrams, only the Wayback Machine's toolbar images. The page versions zip holds page text only, and the 10 loose form A GIFs in from_Chess_site duplicate ones already in the zip.
2. As a stopgap, the 21 missing boards were cut from Declan's full page screenshot (opgainfo1.png) at 514 × 514 px. These crops are kept in [images/screenshot_stopgap/crops](../images/screenshot_stopgap/crops), with the screenshot itself.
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

### Transcription to FEN and checks

- Pieces were read from each original image by sorting the occupied squares into piece shapes and colours (yellow pieces are White, grey pieces are Black), then checked by eye on a sample of boards.
- Every choose-a-move solution in the item files is a legal move for White in its transcribed position (80 of 80).
- Every board has exactly one king per side, and no position has the side not to move in check.
- Every recall probe square holds the answer given in recall.htm (18 of 18).
- Item A31 (c7 to c8) is a pawn promotion; the item code does not say to which piece. A queen is assumed.

### What the image set contains

- images/original: the 98 original images, named by item and code (for example A12_bl524wd6-d8.gif), plus the whole recall figure.
- images/hd: each position redrawn with python-chess (open source) as a vector SVG and a 2000 px PNG, keeping the ACT's original light and dark blue squares and adding board coordinates. Recall items have three images: the position; the blank answer board with the probe square marked by a black circle, as the paper describes; and the full answer screen, which shows the 12 piece types to the right of the board, one row per colour (black above, white below, each in the order king, queen, rook, bishop, knight, pawn), with a square labelled Empty underneath. No original of the answer screen survives. The paper says only that players chose from a list of chess pieces, including a symbol for an empty square, shown to the right of the diagram; the 1998 data show every piece type and empty were chosen. This layout and the Empty label are Declan's choices (30 Nov 2026), consistent with that description.
- data/ACT_positions_FEN.csv: item, code, task, FEN, solution (square to square and standard notation), recall probe square and answer, and the source of each original image.

### Predict-a-move boards (added 30 Nov 2026)

No original images of the 42 predict-a-move positions exist on either archived site: the web page drew its board with a script from the game's move list, and the test program's own screens were never published. A full listing of both sites in the Wayback Machine file index on 30 Nov 2026 confirmed this, and also found no original recall answer screens or practice items.

The 42 positions were therefore redrawn from the game score (Liss vs Hector, 1996) in the same HD style, in [images/hd/predict_a_move](../images/hd/predict_a_move). Each item has three boards: the position shown to the player (P01_item and so on), the board after Liss's move, and the board after Hector's reply, each with the last move highlighted. Item 42 has no reply board, because Black resigned. The positions and moves are listed in [data/predict_a_move_positions.csv](../data/predict_a_move_positions.csv).

## Sources

- van der Maas, H. L. J., and Wagenmakers, E.-J. (2005). A psychometric analysis of chess expertise. American Journal of Psychology, 118(1), 29–60. Procedures, timings, reliabilities and validities.
- Item files from van der Maas's Chess Psychology page (hvandermaas.socsci.uva.nl), archived by the Wayback Machine on 27 April 2019, saved in Desktop/Project3_Chess:
    - opgainfo.htm (WaybackMachine/opgainfo1.html): choose-a-move A items and accuracy
    - form B item file (WaybackMachine/1.html): choose-a-move B items and accuracy
    - vragenspiriteng.htm (WaybackMachine/fully agree.html): motivation items and keying
    - liss.htm (WaybackMachine/LISS scoring: Move and points per move.html): predict-a-move scoring list
    - vragenverbaleng.htm (WaybackMachine/2.html) and vragenverbalnl.htm (from_Chess_site/ACT_vragenverbalnl.htm): verbal knowledge items and key
    - recall.htm (WaybackMachine/recall.htm): recall order, probe squares and answers
- 1998 ACT data, opennkweb.sav (259 players), used to check every key and to recover subscales and the CISRT rule.
- Problem sources named by the item code prefixes: Bloch (bl), Suetin (S), Portisch and Sárközy (po), Euwe (E), and new items by Wagenmakers (ej). Full book references, from the paper's reference list: Bloch, M. (1994). The art of combination. London: International Chess Enterprises. Suetin, A. (1976). Schachstrategie für Fortgeschrittene [Chess strategy for advanced players] (Vols. 1 and 2). Berlin: Sportverlag. Portisch, L., and Sárközy, B. (1986). Endspiele. Thun, Switzerland: Harri Deutsch (printed in the paper as "Enspiele" and "Srközy"). The paper cites no Euwe source; the Euwe items are identified only by their E codes in the item files.
