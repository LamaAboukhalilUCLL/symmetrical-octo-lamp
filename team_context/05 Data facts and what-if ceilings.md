# Data facts and what-if ceilings

Back to [[00 START HERE]]. Counts only, measured on Lama's laptop (29 Nov – 1 Dec). Lecturer labels = the logfile
columns `tarra`, `year`, `classification`; `?` = not readable from the video.

## Logfile rows vs bottles in the video
| Recording | Logfile rows | Tracked bottles | Rows without a bottle | Note |
| --- | --- | --- | --- | --- |
| 14_55 | 112 | 110 | 2 | last 2 rows, year 1900 |
| 14_43 | 172 | 170 | 2 | last 2 rows, year 1900 |
| 13_44 | 156 | 154 | 2 | last 2 rows, year 1900 |
| 14_32 | 174 | 173 | 1 | last row, never in the video |
| 13_15 | 105 | 108 | 1 | 4 tracks without a row (line stop splits) |

## What the operators push (5 recordings, 719 bottles)
| | Operator push (58) | Operator fill (661) |
| --- | --- | --- |
| Year passed (lecturer label) | 20 | 1 |
| Visually NOK (lecturer label) | 14 | 8 |
| Year unreadable (`?`) | 29 | 149 |
| Tare unreadable (`?`) | 31 | 87 |

34 of the 58 operator pushes are explained by "year passed" or "visually NOK". 24 (41%) have no visible reason in the
labels (18 of them with an unreadable year, 17 with an unreadable tare). Every team faces this ceiling.

## 13_44, current reader: why bottles were pushed (154 bottles)
| Push reason | Bottles | Operator pushes among them |
| --- | --- | --- |
| Year not read | 67 | 4 |
| Tare not trusted | 37 | 0 |
| Classifier | 20 | 1 |
| Year passed | 6 | 2 |
| (filled) | 24 | 0 |

- Filling unread-year bottles where the tare is trusted would change only 3 bottles (F3 0.363 → 0.368): the tare is
  the binding limit.
- Coverage vs a human: year read on 73 of 127 human-readable (57%); tare trusted on 31 of 140 (22%); both on 28 of 126.

## Tare format
| | Bottles | Current reader trusts | New reader trusts |
| --- | --- | --- | --- |
| Tare with two decimals | 31 | 0 (0%) | 21 (68%) |
| Tare with one decimal | 535 | 121 (23%) | 182 (34%) |

## What-if ceilings (new reader, classifier off, 5 recordings, mean F3)
Each row fixes one problem perfectly with the logfile truth. These are upper bounds to choose priorities, never rules.

| What if… | Mean F3 | Fills | Operator pushes filled |
| --- | --- | --- | --- |
| Candidate as it is | 0.526 | 184 | 1 |
| Every human-readable year is read | 0.518 | 197 | 2 |
| Unreadable year = fill (policy) | 0.514 | 202 | 3 |
| **Every known tare is read** | **0.584** | 357 | 4 |
| Perfect human-level reading (year + tare) | 0.656 | 512 | 7 |
| Perfect reading + unreadable year = fill | 0.778 | 643 | 9 |
| Push everything (baseline) | 0.459 | 0 | 0 |

- The tare is the biggest single lever. Year reading alone does nothing without the tare.
- As reading improves, more operator pushes get filled: the classifier and the push rules matter more then.

## F3 arithmetic on 13_44 (7 operator pushes, all caught)
F3 = 10·P·R / (9·P + R) with P = 7 / pushed. 24 fills → 0.36 · 50 fills → ~0.41 · 85 fills → ~0.53 ·
100 fills → ~0.59. Missing one operator push costs ~0.06.

## Related
[[04 Flaws and root causes]] (what these facts mean) · [[03 Metrics, WS8 result and WS9 ranking]] (the metric
definitions) · [[06 Open questions for the lecturer]] (questions these facts raise)
