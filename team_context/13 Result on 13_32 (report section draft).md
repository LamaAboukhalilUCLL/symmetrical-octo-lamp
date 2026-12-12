# Result on 13_32: report section draft

> For the report writers (Mylene, Lina) and the slides (Lina, Mikheil). Counts only: no per-bottle logfile values,
> no images in this note. Run once on 12 Dec at tag `13_32-freeze` (commit 6819416) on Lama's laptop, exactly as in
> `docs/RUN_13_32.md`. Nothing was changed after seeing the result. Related: [[12 Issues for the final deadline (13 Dec)]],
> [[05 Data facts and what-if ceilings]].

## 1. The result (the official 13_32 numbers)

| Metric (lecturer's ranking weight) | Our system | Push every bottle |
|---|---|---|
| Dangerous fills (3×) | **0 of 116 (0 %)** | 0 |
| Push F3 (2×) | **0.462** | 0.512 |
| RMSdev over filled bottles (1×) | **36 g** (42 fills) | none filled |

116 bottles seen in the video, all 116 seen by all 3 cameras and linked to a logfile row (colour agreement 97 %);
the logfile has 120 rows, the last 4 have no bottle in the video and are not scored (#136).

## 2. What the system does for the client

- **Fills 42 of 116 bottles automatically (36 %)** and sends 74 to the operator. Push-everything automates nothing:
  every bottle goes back to manual handling.
- **Every fill is safe:** 0 dangerous fills, 41 of 42 fills within 100 g of the correct amount, largest overfill 10 g.
- **39 of the 42 fills agree with the operator.**
- **8 of the 11 operator pushes are caught** (7 because the year could not be read, 1 because the year was read as
  expired).

## 3. Why F3 is below push-everything (say this straight)

- F3 with β = 3 weighs recall 9× more than precision. 13_32 has only 11 operator pushes, so **each missed push costs
  about 0.05 F3**, and push-everything is unusually strong here (0.512; it was 0.323 on 13_44).
- **We missed 3 operator pushes, and all 3 were read correctly:** a valid (not expired) year, the tare read exactly as
  in the logfile, lecturer classification "ok", visual classifier score close to 0. Nothing in the labelled data
  explains why these bottles were pushed. Any system that fills correctly read, valid bottles fills them too.
- **This case never happened on the 5 dev recordings:** there the frozen version filled 0 operator pushes (test bench,
  column "op. pushes filled"). On dev, bottles with a valid year are pushed by the operator only 1 to 8 % of the time,
  so there is no hidden "due soon" rule we could have learned.
- Observation (hypothesis, not proven): two of the three show rust / peeling paint on the guard ring. Tested on the dev
  recordings in issue I10 (post-test).

## 4. Dev → test: the gap, honestly

- Dev (leave-one-out, choose on 4 and score the 5th): mean F3 0.567 vs push-everything 0.462, **better than
  push-everything on all 5 recordings**, 0 dangerous fills everywhere.
- Test: 0.462 vs 0.512. Two causes: (a) about 30 variants were tried on the same 5 recordings, which makes dev numbers
  optimistic; (b) 13_32 contains operator pushes of bottles that look and read as fine, which the dev data did not.
- **Not a reader failure:** the reader worked on 13_32 as on dev (year read for 58 % of bottles vs 51 to 62 % on dev;
  tare 50 % vs 49 to 57 %).
- **Safety generalised fully:** 0 dangerous fills on dev and on the unseen recording, RMSdev 36 g (dev 17 to 31 g).

### Which tare is the truth (checked against the video, 12 Dec)
- The WS8 slide: "Dangerous fills = those filled with +500 gr. **Use lector tare as reference.**" Our scoring does
  exactly that (`tarra`; Primagaz's `Pr_Tare_KG` only when `tarra` is '?'): 0 dangerous fills.
- For RMSdev the slide allows "either lector or Primagaz". Against the lecturer's tare: **36 g**. Against Primagaz's
  tare column: 888 g, but that comes from **one single bottle**: its printed tare (clearly visible on the back-right
  camera; read the same by our reader five times and by the lecturer) is more than 5 kg above Primagaz's register
  value, and the register value does not fit a bottle of that size: the register is wrong for that bottle. Without
  it, RMSdev against Primagaz is 33 g. (No single bottle's tare values in shared text.) On 13_44 both columns gave 0 g.
- Point for the report: "we compared the reference data with the video": 75 of 82 bottles with both tares agree
  exactly; the one large disagreement is a Primagaz register error, not an AI error.

## 5. Reproducibility

- Tag `13_32-freeze` = 6819416, frozen before 13_32 was opened (PR #162). Settings: 14 photos per camera, PP-OCRv6
  small reader on the GPU, one-camera tare rule (≥ 4 readings within 0.1 kg, lowest used, no dissent), classifier off,
  unread year = push.
- Camera offsets for 13_32 measured and fixed in `configs/sync_offsets.yaml` (back_right 54 frames; the automatic
  search stopped at its 46-frame limit). The bottle pairing is identical either way (499 of 499 tracks), so this is a
  documented calibration, as for 13_15 in #84.
- Commands: `docs/RUN_13_32.md`; second-PC rerun: issue I-list (Victor).

## 6. After the test (not part of the 13_32 score; measured on dev only)

1. **Is corrosion on the guard ring an operator signal?** Blind labelling of the 24 unexplained dev pushes plus 50
   fills (I10). If yes: a visual guard-ring check is the next model.
2. **A reader trained on our print.** Most "year not read" cases are garbled digits on a found print line; a larger
   off-the-shelf model raised F3 but caused a 3 kg misread (a dangerous fill), so a general model is not the answer:
   fine-tune on our own crops, labelled automatically from the logfiles. **Measured on dev (12 Dec, counts only):**
   of 29,708 crops the reader finds a print line on 7,478; 3,818 of those contain the true tare and 3,526 the true
   year. **1,691 line crops have the tare right but the year garbled:** the line is the right one and its correct
   year is known from the logfile, so they are labelled training examples without any hand labelling. 477 of the 711
   dev bottles have at least one such labelable line. Of the 146 bottles whose year the vote did not read (year known
   in the logfile), 64 have a labelable line: the first target for a trained reader. Not done in time: it needs
   line-crop export, training, and the full leave-one-out check with the safety gate (a misread tare is a dangerous
   fill), estimated at several days.
3. Ceiling analysis on dev: perfect year reading alone → 0.552, perfect tare → 0.590, both → 0.664. The rest is
   operator pushes without a visible reason.
4. **Tried after the test (dev only, 12 Dec): more photos do not help.** 28 photos per camera instead of 14, same
   reader and decision, held-out detectors: fills went down (227 / 212 / 201 at 4 / 6 / 8 agreeing readings, vs 232),
   mean F3 0.550 / 0.542 / 0.537 vs 0.567, and at 4 readings two trusted tares were 2 and 3.3 kg off (safety gate
   FAIL) and one operator push was filled. More frames of the same bottle add more misreads than agreements: the
   bottleneck is the reader itself, not the amount of evidence. This supports point 2 (a reader trained on our print).
   The frozen version stays the best; 13_32 was not scored again.
5. **Tried after the test (dev only, 12 Dec): why the tare rule is strict.** The biggest tare reason on dev is ONE
   disagreeing reading blocking a tare that many readings agree on (86 good bottles). Looser rule: the largest group of
   ≥ 4 agreeing readings wins, even if another reading disagrees. Result: mean F3 **0.600** and **304 fills** (frozen
   0.567, 232), but **1 dangerous fill** (also at ≥ 5 and ≥ 6 readings) and a tare 5.8 kg off (even at ≥ 8). Both
   checked against the lecturer's AND Primagaz's tare, which agree:
   - 13_44: the reader read a "0" as an "8" on 7 photos (5 back-right, 2 back-left): tare 8 kg too high. The only
     disagreeing photo had the true tare. Majority rule = 8 kg too much gas; our rule pushes the bottle.
   - 13_15: the back-right camera read the **neighbouring bottle** on 11 photos: the step 11 line-stop error (#131).
   **So "no reading disagrees" is what stops a repeated misread and a camera looking at the wrong bottle.** This is the
   best argument for the slides: we could fill 30 % more bottles, but not safely. Slide figure 4
   (`4_why_the_tare_rule_is_strict_dev.png`). Bench `posttest_majority_tare` (branch `posttest-experiments`).

## One line for the slides

**"On the unseen recording: 0 dangerous fills, 36 % of bottles filled automatically with gas within 100 g. F3 0.46 vs
0.51 for push-everything: 3 operator pushes were bottles that look and read as valid."**

## About photos of the 3 bottles

Showing them makes the point strongest, but Primagaz frames go into the report only if the team agrees the report may
contain frames (the lecturer owns the data). Never on a cloud drive or chat. Otherwise describe them as in section 3.
