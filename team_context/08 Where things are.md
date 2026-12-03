# Where things are

Back to [[00 START HERE]].

## Repository (GitHub, private): LamaAboukhalilUCLL/Team6-SixthSense
| What | Where |
| --- | --- |
| Pipeline scripts | `src/` (02 track, 11 sync, 13 link, 14 crops, 15 classifier, 19 OCR vote, 34 benchmark, 35 acceptance, 36 print-line reader, 37 leave-one-out, 38 textband data, 21 run pipeline) |
| Tests | `tests/` (run: `python -m unittest discover -s tests`) |
| 13_32 runbook | `docs/RUN_13_32.md` (freeze table, exact commands) |
| New recording guide | `docs/NEW_RECORDING.md` |
| Recordings and roles | `configs/recordings.yaml` |
| Camera offsets | `configs/sync_offsets.yaml` |
| Scorecard criteria | `configs/scorecard.yaml` (WS7, background only) |
| README | latest overview of methods and results |

Key merged PRs (Nov 2026): #121 ranking criteria + scorecard · #122 WS8 benchmark · #123/#125 front-camera OCR ·
#124 acceptance checks · #126 print-line reader (36/38) · #127 link fix for line stops · #129 camera vote ·
#130 fragment pooling option (off by default) · #132 leave-one-out threshold step (37).

## Local only (never in git): Lama's laptop
| What | Where |
| --- | --- |
| Videos and logfiles | `data/videos/`, `data/logfiles/` |
| Results per step | `results/<step>/<recording>/` |
| Classifier weights | `runs/classify/loro_no<rec>_final/` (held out), `nok_cv_320_final` |
| Print-line detectors | `runs/detect/textband_no<rec>/` (held out), `textband_all` (for 13_32) |
| WS8 benchmark outputs | `results/34_benchmark/ws8_13_44_lama_back*/` |
| Held-out acceptance | `results/35_acceptance/band7_c2a_none/` |

## Readers' result files (per recording)
- Current reader: `results/19_inspect/<rec>/ocr_640x7+front7_min1u.csv`
- New reader (camera vote): `results/19_inspect/<rec>/ocr_band7_min1usc2a.csv`

## Other material
- Our WS8 submission (no images, so it is in git): [[GASS_WS8_Report_Sixth_Sense-1.pdf]] in
  `assignments/group_assignments/ws8/`, with the task in [[Instructions ws8 (submitted)]].
- Course vault (this Obsidian vault): lecturer slides and our earlier report PDFs stay local (not in git: they
  contain bottle images).
- Text labels for the print-line reader: a pack of 312 print-line boxes (built 29 Nov) to type, used to score and
  train a better reader. Not the CVAT boxes. Task 1.0 in [[09 Plan to 6 December]]; get the pack from Lama privately.

## Related
[[01 Project and pipeline]] (what each script does) · [[07 Rules and workflow]] (what may go in git)
