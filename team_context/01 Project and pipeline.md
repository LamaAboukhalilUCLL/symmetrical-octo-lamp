# Project and pipeline

Back to [[00 START HERE]].

## The task
Gas bottles pass on a conveyor line. For every bottle the system decides **push** (take it off the line) or **fill**
(fill it to tare + 15 kg of gas). A bottle should be pushed when it is not OK: wrong owner or old type, damaged or
dirty, approval year passed or not verifiable, tare not readable. The tare (empty weight) is printed on the bottle.
A wrong tare is the only way to overfill: fill = AI tare + 15 kg.

## Recordings
| Recording | Logfile rows | Bottles in the video (our tracker) | Role |
| --- | --- | --- | --- |
| 14_55 | 112 | 110 | dev |
| 14_43 | 172 | 170 | dev |
| 13_44 | 156 | 154 | dev; the WS8 benchmark recording |
| 14_32 | 174 | 173 | dev |
| 13_15 | 105 | 108 tracks (line stop splits some) | dev (was our own "test" since WS6) |
| 13_32 | ? | ? | **official test**, released 1 Dec; run once with frozen settings |

All 5 dev recordings are used "held out in turn": every model or setting is tested on a recording it never saw.
Each recording has 4 cameras: front, back_left, back_right and **top**. The pipeline uses only the first three.
Logfile (per recording, local only): operator decision `Primagaz_status`, Primagaz tare, lecturer's tare and year
readings (`tarra`, `year`, `?` when unreadable from the video), lecturer's visual `classification`.

## Pipeline (scripts in `src/` of the Team6-SixthSense repo)
| Step | Script | What it does |
| --- | --- | --- |
| 02 | track | YOLO bottle detector + ByteTrack per camera |
| 11 | sync | one global id per bottle across the 3 cameras (works: 154 of 154 on 13_44) |
| 13 | link logfile | links each global id to a logfile row (passing order + colour check); Mylene's fragment merge for line stops |
| 14 | crops | crops per bottle and camera (classifier crops; OCR crops 7 per camera) |
| 15 | classifier | yolo26n-cls 320 px, OK/NOK per bottle (max over crops); leave-one-recording-out models `loro_no<rec>` |
| 19 | OCR vote + decision inputs | parses year and tare per crop, votes per bottle |
| 36 | print-line reader | YOLO detector for the printed tare/year line (`textband_*`) + RapidOCR on the box |
| 38 | textband datasets | builds the detector datasets from 300 labelled crops |
| 34 | WS8 benchmark | push/fill decision + the 3 WS8 metrics + push-everything baseline |
| 35 | acceptance | checks per recording (no dangerous fill, F3 above push-everything, no trusted tare > 0.5 kg off, held-out models) |
| 37 | leave-one-out threshold | picks the classifier threshold on 4 recordings, scores the 5th |
| 21 | run pipeline | runs 02 → 11 → 13 → 14 (+ OCR) for a recording; `--status` |
| 20 / app.py | dashboard video / control room | visual demo (localhost) |
| 32 / 33 | scorecard / timing | own ranking criteria (WS7, superseded by WS8 metrics) / time per bottle (4.9 s on a laptop) |

## The push/fill decision (34)
Push when, in this order: no decision (bottle not tracked) → classifier says NOK → year passed → year not read →
tare not trusted. Otherwise fill to tare + 15 kg. A tare is trusted when at least 2 crops agree (old reader), or when
2 different cameras agree and no crop reads another tare (new reader, "camera vote").

## The two readers
| | Current reader (used for the WS8 numbers) | New reader (candidate for 13_32) |
| --- | --- | --- |
| How | EasyOCR on whole-bottle crops shrunk to 640 px, back + front cameras | print-line detector finds the text line, RapidOCR reads it at full resolution |
| Trust rule | 2 crops agree | 2 cameras agree + no crop disagrees |
| Held out, 5 recordings, classifier off | 107 fills, 1 tare > 0.5 kg off, 4 of 5 recordings pass | 184 fills, 0 tares off, 0 dangerous, 5 of 5 pass |
| Known bug | cannot parse a tare with two decimals ([[04 Flaws and root causes]]) | handles it |

Runbook for 13_32: `docs/RUN_13_32.md` in the repo.

## Related
[[03 Metrics, WS8 result and WS9 ranking]] (how it scored) · [[04 Flaws and root causes]] (what is wrong with it) ·
[[05 Data facts and what-if ceilings]] (the measurements) · [[08 Where things are]] (where the code and files are)
