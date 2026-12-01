# Metrics, WS8 result and WS9 ranking

Back to [[00 START HERE]].

## The 3 official metrics (WS8 slides)
- **Dangerously overfilled bottles:** filled AND (AI tare − true tare) > 500 g, as % of all bottles presented.
- **Push F3** (β = 3): AI push vs the operator's decision (`Primagaz_status`). Recall counts 9× more than precision.
- **RMSdev of the filled net gas weight:** for each filled bottle, deviation = AI tare − true tare; RMS in grams over
  the **filled bottles only**.
- **Ranking:** weighted score = 3 × rank(dangerous) + 2 × rank(F3) + 1 × rank(RMSdev), ties get the average rank.
  Lowest score wins.

## Our WS8 numbers on 13_44 (current reader, classifier `loro_no1344` at 0.3, Lama's laptop, commit `bcd4b91`)
Submitted on 29 Nov: [[GASS_WS8_Report_Sixth_Sense-1.pdf]] (task: [[Instructions ws8 (submitted)]]).

| | As reported (156 rows) | Corrected (154 bottles in the video) | Push every bottle |
| --- | --- | --- | --- |
| Dangerous fills | 0 | 0 | 0 |
| Push F3 | 0.359 | 0.363 | 0.32 (0.323 on 154) |
| RMSdev | 0 g (24 fills) | 0 g | – |

All 31 tares we trusted on 13_44 (24 filled + 7 on pushed bottles) were exact against both the lecturer's and
Primagaz's tare. That is why RMSdev is 0. It also means we fill only the easiest bottles: 24 of 154.

## The class ranking on 13_44 (WS9, 1 Dec; from the lecturer's slide)
| Team | Bottles seen | Dangerous | F3 | RMSdev (g) | Weighted score |
| --- | --- | --- | --- | --- | --- |
| Gas_Enthusiasts | 154 | 0 | 0.53 | 46 | 31 |
| Jean_Claude_Vandamme | 156 | 0 | 0.50 | 46 | 33 |
| Inspectra | 150 | 0 | 0.45 | 15 | 34.5 |
| Hardcoders | 154 | 0 | 0.54 | 709 | 34.5 |
| Gassy Smalls | 156 | 0 | 0.48 | 49 | 36.5 |
| FarSight | 154 | 0 | 0.44 | 16 | 37.5 |
| GazLighters | 156 | 0 | 0.43 | 8 | 38.5 |
| **Sixth Sense (us)** | 156 | 0 | **0.36** | **0** | **45** |
| Global Variables | 153 | 0 | 0.37 | 9.8 | 45.5 |
| AIVengers | 156 | 0 | 0.37 | 77 | 49.5 |
| Group 9 ACS | 149 | 0 | 0.33 | 100 | 56.5 |
| Group 4 | 156 | 2 | 0.44 | 402 | 66 |
| Gas_Detectives | 156 | 5 | 0.41 | 1830 | 77 |
| Group 9 TI | 59 | 1 | 0.20 | 1916 | 84 |

The last scores are partly cut off in the photo of the slide.

## What the ranking tells us
- Our points: dangerous rank ~6.5 (shared by 12–13 teams) × 3 = 19.5; **F3 rank 12 × 2 = 24**; RMSdev rank 1.5 × 1.
- F3 is the whole gap. With our other numbers unchanged, F3 ≈ 0.44 would give about 2nd–4th, F3 ≈ 0.48 about 1st.
  Every F3 rank gained is worth 2 points; every RMSdev rank lost costs only 1.
- F3 0.53 with all 7 pushes caught means about 85 of 154 bottles filled. We filled 24.
- Zero dangerous fills is the norm on 13_44, not an advantage. On an unseen recording (13_32) it may become one.

## The new reader on 13_44 (held out, for comparison only)
50–53 fills, F3 0.355–0.361, RMSdev 25 g, 0 dangerous, 6 of 7 operator pushes caught. It fills twice as many bottles,
but F3 stays flat because it also fills one operator push that has no visible reason (one missed push costs about
0.06 F3 here). Over all 5 recordings it is clearly better: see [[01 Project and pipeline]].

## Related
[[04 Flaws and root causes]] (why F3 is low) · [[05 Data facts and what-if ceilings]] (F3 arithmetic and ceilings) ·
[[02 Timeline and lecturer feedback]] (WS8 and WS9 in the timeline) · [[06 Open questions for the lecturer]]
