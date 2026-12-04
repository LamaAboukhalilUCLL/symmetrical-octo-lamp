# Plan to 6 December (8 points, issue-ready)

Back to [[00 START HERE]]. Agreed in the team call of 1 Dec. Built from [[04 Flaws and root causes]],
[[05 Data facts and what-if ceilings]] and the lecturer's tips (Lina's notes in [[02 Timeline and lecturer feedback]]).
Each task below = one GitHub issue. Pick one, put your name on the issue, keep it up to date (it counts for points).

## Goal and priorities
- **Raise push F3 without a single dangerous fill.** F3 first, RMSdev second (it counts once; keep it near the
  leaders' 8–50 g), 0 dangerous fills is non-negotiable.
- Every change is tested on the 5 dev recordings, **chosen on 4 and scored on the 5th**. 13_32 is never used to
  choose anything; it runs once after the freeze.
- A change enters the 13_32 version only if it passes the gate (below). Otherwise it is shown as "after the test".

## Timeline
| When | Milestone |
| --- | --- |
| Tue 1 Dec, evening | Lecturer answers recorded in [[06 Open questions for the lecturer]]; P0 test bench and 4.1 started |
| Wed 2 Dec, 22:00 | Results of the tare, year and classifier experiments in the test bench table |
| **Thu 3 Dec, 18:00** | **Gate review → freeze** (tag `13_32-freeze`) |
| Fri 4 Dec | 13_32 run once on Lama's laptop + repeat on a second PC; results video |
| Sat 5 – Sun 6 Dec | Report on 13_32 (due 6 Dec); README and issues up to date |
| Tue 8 Dec | Podium |
| Slot − 7 days | Slides + demo video (presentation 9–16 Dec) |

## The gate (decides what goes into the 13_32 version)
On all 5 recordings, each scored with choices made on the other 4:
1. 0 dangerous fills on every recording.
2. No trusted tare more than 0.5 kg off.
3. F3 above push-everything on every recording.
4. Mean F3 higher than the current candidate (0.526, new reader, classifier off), and no recording more than 0.02 lower.
5. Code merged with tests green; the numbers reproduce on main.

## Overview (copy each row into a GitHub issue)
| ID | Task | Hours | People | Before freeze? |
| --- | --- | --- | --- | --- |
| P0 | Shared test bench: one command → table per recording | 3–4 | 1 | yes, first |
| 1.0 | Type the text of the 312 print-line boxes (pack ready) | 1 | 1–2 | yes, first |
| 1.1 | Tare agreement options (tolerance, lowest/median, cameras) | 3 | 1 | yes |
| 1.2 | Run the tare grid on 5 recordings, choose on 4 / score the 5th | 2 | 1 | yes |
| 1.3 | Look at every new fill with error > 100 g (crops) | 2 | 1–2 | yes |
| 1.4 | Compare readers on the 312 typed print-line boxes | 4 | 1 | yes |
| 1.5 | Rerun the best reader on 5 recordings (compute) | 1 + compute | 1 | yes, if 1.4 wins |
| 2.1 | Visual audit of unreadable years (analysis only) | 3 | 2 | yes |
| 2.2 | Why we miss readable years (13_44 first) | 2 | 1 | yes |
| 2.3 | Year policy experiment (push vs fill) + lecturer answer | 1 | 1 | yes |
| 3.1 | Classifier ablation with the new reader | 2 | 1 | yes |
| 3.2 | Visual check of classifier false pushes and misses | 2 | 1 | yes |
| 3.3 | Classifier provenance for 13_32 (or retrain, documented) | 1–3 | 1 | yes |
| 4.1 | Score tracked bottles only; list phantom logfile rows | 2–3 | 1 | yes, first |
| 4.2 | 13_15: 108 tracks vs 105 rows (time-boxed) | 3 | 1 | only if the gate holds |
| 4.3 | WS8 numbers on 154 bottles for the report | 0.5 | 1 | yes |
| 5.1 | Top camera: what is visible, how often | 1.5 | 1 | yes |
| 5.2 | Sync the top camera to the global ids | 3–4 | 1 | yes (go/no-go Thu 12:00) |
| 5.3 | Top-view crops + OCR as a 4th camera in the vote | 4 | 1–2 | only if the gate holds |
| 6.1 | Dashboard and app open from a fresh clone | 2 | 1 | either |
| 6.2 | Dashboard shows decision, push reason, tare, year | 3 | 1 | either |
| 6.3 | Results video on 13_32 | 1 | 1 | after the run |
| 7.1 | List dead, superseded and over-long code | 2 | 1 | yes (list only) |
| 7.2 | Remove / shorten it (no behaviour change) | 3 | 1 | after the run |
| 7.3 | README up to date | 2 | 1 | after the run |
| 7.4 | GitHub issues up to date (ongoing) | 1 + daily | 1 | ongoing |
| 8.1 | Pinned requirements; commit, machine, weights in every summary | 2 | 1 | yes |
| 8.2 | One command per reported number | 2 | 1 | yes |
| 8.3 | Second-PC rerun (13_44 now, 13_32 on Fri) | 2 + compute | 1 | yes / Fri |
| 8.4 | Weights: hashes + private download place | 1 | 1 | yes |
| D1 | Report on 13_32 (due 6 Dec) | 4 | 2 | after the run |
| D2 | Slides: client part + lecturer part, who did what | 6 | 2–3 | after the run |
| D3 | Demo video, reproducible | 1 | 1 | after the run |

Total ≈ 75 hours: about 15 hours per person.

---

## P0 · Shared test bench (do first)
- **Why:** five people testing variants need one identical scoreboard, or the results cannot be compared.
- **Steps:** one script (on top of 34/35/37) that takes a variant (OCR file, tare rule, year rule, classifier
  threshold) and prints, per recording and pooled: bottles seen, fills, dangerous, F3, push-all F3, RMSdev, worst tare
  error, operator pushes filled. Option to choose a parameter on 4 recordings and score the 5th.
- **Done when:** the current candidate reproduces (184 fills, 0 dangerous, mean F3 0.526) and the output states machine,
  commit and weights. **Hours 3–4 · 1 person.**

## 1 · Tare (main F3 lever)
Step-by-step guide with the exact rule, tests and commands: [[10 Tare task guide (issue 133)]].

**1.0 Type the print-line text.** Not the CVAT job (that drew the boxes and trained the detector). Lama has a pack
of 312 small images, one per labelled box (print line, date stamp, tare plate), with `boxes.csv` and a how-to: type
exactly the text you see, `?` for an unreadable character. It lets us score each OCR reader per character (1.4).
The pack holds bottle images: get it from Lama privately (USB / direct transfer), never via cloud or Discord, and
send back only `boxes.csv`. *Done when:* all 312 rows filled. **1 h · 1–2 people** (split the rows).

**1.1 Tare agreement options.** Today two readings must be identical. Add options, default = today:
agreement tolerance 0 / 0.1 / 0.2 / 0.3 kg; value used when readings differ: lowest or median (lowest = safe: a too-low
tare underfills, a too-high tare overfills); minimum cameras 1 or 2. Unit tests. *Done when:* options exist, defaults
give identical results. **3 h · 1 person.**

**1.2 Tare grid.** Run every combination on the 5 recordings with P0; choose on 4, score the 5th. Report F3, RMSdev,
dangerous per option, and which option wins how often. *Done when:* a table in the issue, with the winner and its
held-out numbers. **2 h · 1 person.** Depends on P0, 1.1.

**1.3 Look at the risky fills.** For the winning option, open the crops of every newly filled bottle whose tare is
> 100 g off and note why (misread digit, sticker, date). *Done when:* list with causes; any pattern turned into a
test case. **2 h · 1–2 people** (one runs, one looks).

**1.4 Reader comparison on typed boxes.** With the 312 typed print-line boxes: score RapidOCR today vs a stronger
recognition model and filter variants: exact tare, exact year, character error rate. *Done when:* table + chosen
reader. **4 h · 1 person.** Depends on 1.0.

**1.5 Rerun the best reader.** Only if 1.4 beats today: rerun 36 on the 5 recordings with held-out detectors, then
1.2 again. **1 h + compute · 1 person.** Same machine and CPU/GPU setting as the 13_32 run.

## 2 · Unreadable years
Step-by-step guide with numbers, cause codes and the review script: [[11 Unreadable years guide (issue 134)]].

**2.1 Visual audit (analysis only, never a rule).** Sample about 15 bottles per recording whose year the lecturer
marked `?`: is a year visible in any camera (including the top view)? Note where. Two people label separately, then
compare. *Done when:* counts per recording (readable / not), agreement between the two labellers.
**3 h · 2 people.** The operator's decision is never used to define readability: the system cannot know it.

**2.2 Missed readable years.** On 13_44, 54 of 127 human-readable years are not read. Check a sample: no date box
found, wrong text, parse rule, two-digit year? *Done when:* causes counted; fixes as separate issues.
**2 h · 1 person.**

**2.3 Year policy.** With P0: unread year → push (today) vs fill when the tare is trusted, combined with the 1.2
winner. Decide with the lecturer's answer (question 2). *Done when:* table + decision written in the issue.
**1 h · 1 person.**

## 3 · NOK classifier
**3.1 Ablation.** With the new reader and the 1.2 winner: classifier off / 0.5 / 0.7 / 0.9 (step 37 chooses held out).
Which operator pushes does it catch, how many false pushes? *Done when:* table + chosen threshold.
**2 h · 1 person.**

**3.2 Visual check.** Open the false pushes and the missed visual NOK bottles; group by reason (dirt, brand, light).
Material for "zoom in on the weak spots" in the presentation. **2 h · 1 person.** No images in git.

**3.3 Provenance.** Prove the 13_32 classifier never saw any image named 13_32, or retrain a final model on the 5 dev
recordings with a written data list. No proof = classifier off for 13_32. **1–3 h · 1 person.**

## 4 · 154 vs 156 (bottles in the video vs logfile rows)
**4.1 Score bottles, not rows.** In 34/35: a logfile row without a tracked bottle gets no decision and is listed
separately; every summary states "seen: N bottles, logfile: M rows". Tests. *Done when:* 13_44 shows 154 bottles,
F3 0.363. **2–3 h · 1 person.** Do first: every experiment uses it.

**4.2 13_15 tracks (time-boxed 3 h).** 108 tracks for 105 rows (line stop). Check against the video; Mylene's step-11
issue (#131). Enters the 13_32 version only if tests and the gate hold. **3 h · 1 person.**

**4.3 WS8 numbers on 154.** Recompute the WS8 table on 154 bottles for the report. **0.5 h · 1 person.**

## 5 · Top camera (13_32 has a top view)
**5.1 What is visible.** 30 bottles from the top view: year, tare plate, collar text? How often readable?
*Done when:* counts + go/no-go for 5.2. **1.5 h · 1 person.**

**5.2 Sync.** Add the top camera to step 11 (offset search like the other cameras). *Done when:* global ids matched on
2 recordings, checked on the video. **3–4 h · 1 person.** Go/no-go Thu 12:00.

**5.3 Read it.** Top-view crops + OCR as a 4th camera in the vote; test held out with P0. Enters the 13_32 version only
if the gate holds; otherwise it is an "after the test" result for the presentation. **4 h · 1–2 people.**

## 6 · Dashboard
**6.1 Opens from a fresh clone** with the README commands (app.py, 20_dashboard). Fix what breaks. **2 h · 1 person.**
**6.2 Shows the real decision:** push/fill, push reason, tare, year, per bottle, from 34. **3 h · 1 person.**
**6.3 Results video on 13_32** after the run (lecturer: everyone must be able to reproduce it). **1 h · 1 person.**

## 7 · Clean code
**7.1 List** dead, superseded and over-long code (no changes before the freeze on the run path). **2 h · 1 person.**
**7.2 Clean** after the 13_32 run: remove or shorten, tests green, the 13_32 numbers reproduce identically.
**3 h · 1 person.**
**7.3 README** reflects the current pipeline, results and how to run (lecturer: keep it updated). **2 h · 1 person.**
**7.4 Issues** closed when done, updated when not, PRs linked. Ongoing, about 15 min a day. **1 person.**

## 8 · Reproducible results
**8.1** Pinned requirements (UTF-8); every summary records commit, machine, package versions, weights hash.
**2 h · 1 person.**
**8.2** One documented command per reported number (README + `docs/RUN_13_32.md`). **2 h · 1 person.**
**8.3** Second PC reruns the 13_44 benchmark now and 13_32 on Friday; differences listed. **2 h + compute · 1 person.**
**8.4** Weights: SHA-256 list + a private download place (never public). **1 h · 1 person.**

## Deliverables
**D1 Report on 13_32 (6 Dec):** frozen settings table, the 3 metrics next to push-everything, 154-style bottle count,
what changed since WS8, weak spots. **4 h · 2 people.**
**D2 Slides:** part 1 for the client (Primagaz), part 2 for the lecturer (method, tests, numbers); one slide on who did
what. **6 h · 2–3 people.**
**D3 Demo video:** dashboard on test footage, reproducible by anyone. **1 h · 1 person.**

## Related
[[03 Metrics, WS8 result and WS9 ranking]] · [[04 Flaws and root causes]] · [[05 Data facts and what-if ceilings]] ·
[[06 Open questions for the lecturer]] · [[07 Rules and workflow]]
