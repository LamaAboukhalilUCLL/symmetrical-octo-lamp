# Unreadable years guide (issue #134)

Back to [[00 START HERE]] · plan: [[09 Plan to 6 December]] · numbers: [[05 Data facts and what-if ceilings]] ·
sister guide: [[10 Tare task guide (issue 133)]]. Written 4 Dec for whoever takes #134 (first: Mikheil).
Script: `team_context/tools/year_review.py` (in this repo).

## 1. Why the year matters
Our decision pushes a bottle when its year is **not read** ("year not read", our biggest push reason) or when the
year has **passed** (before 2025). So:
- a year we **miss** → a good bottle is pushed → lower F3;
- a year we read **wrong** → risky both ways: an expired bottle can look valid (filled), a valid one can look expired.
The year rule never causes a dangerous fill (only the tare can), but it decides most of our pushes.

## 2. What the reader does today (new reader: detector + RapidOCR)
1. Step 36 finds the boxes on each crop. **It reads only the `print_line` box** (e.g. `TARE 10.8KG 2031 P15Y`).
   **The `date_stamp` box is found but never read** (step 36's own header: "date_stamp: never read").
2. `parse_band()` in step 19 takes the year from that text: a 4-digit number 19xx/20xx between 2000 and 2045
   (`DUE_YEARS`); if there are several, the largest. A 2-digit year (`31`), a `04/31` style date or a garbled digit
   (`2O31`) gives no year.
3. `vote()` takes the most frequent year over the bottle's crops; with `--unique` a tie gives no year.

## 3. The numbers (new reader, 5 recordings, Lama's laptop, 4 Dec)
| Recording | Years a human can read | Read right | Read wrong | Missed | Lecturer `?` |
| --- | --- | --- | --- | --- | --- |
| 14_55 | 68 | 51 | 2 | 15 | 42 |
| 14_43 | 138 | 84 | 10 | 44 | 32 |
| 13_44 | 127 | 82 | 5 | 40 | 27 |
| 14_32 | 125 | 84 | 3 | 38 | 48 |
| 13_15 | 81 | 43 | 5 | 33 | 23 |
| **Total** | **539** | **344 (64%)** | **25** | **170 (32%)** | 172 |

First cause of the 170 misses (automatic, from the per-crop readings):
- **95: a print line was read, but its text holds no year.** Suspects: the year is only in the date stamp (never
  read), or the digits are garbled, or the format is rejected.
- **56: no print line read in any camera.**
- **19: a year was read in some crops, but the vote dropped it** (tie).

## 4. Task 2.2: why we miss (and misread) years
**Goal:** a count of causes, so we know which fix gains the most. Analysis only: no change to the pipeline.

1. Pull main and this context repo. You need (all in Lama's USB pack): `results/19_inspect/<rec>/ocr_crops_band7.csv`
   and `ocr_band7_min1usc2a.csv`, `results/13_link/<rec>/bottles.csv`, `results/14_crops/<rec>/crops.csv`, the
   logfiles in `data/logfiles/`, and the crop images `results/14_crops/<rec>_ocr_full7/`.
2. From the Team6-SixthSense repo root run:
   `python <path to>/team_context/tools/year_review.py --out ../year_review`
   It prints the table above (check that your numbers match: that is also a second-PC check) and writes, **outside
   the repo**, one `review_<rec>.csv` per recording: every missed or wrong year with the reader's text per crop
   (`line_texts`), the years found in crops, and an automatic `first_cause`.
3. Start with **13_44**, then 14_43 (most misses). For each row, open the crops of that `global_id`
   (`results/14_crops/<rec>_ocr_full7/crops.csv` lists the image files per global id) and fill the column `cause` with
   **one** of these codes:

   | Code | Cause |
   | --- | --- |
   | A | the year is not on the print line: it is only in the **date stamp** (or elsewhere on the bottle) |
   | B | the print line shows the year, but the OCR text garbled it (letters for digits, missing digits) |
   | C | the year is printed in a format the parser rejects (2 digits, `04/31`, outside 2000–2045) |
   | D | the print line is not visible in any camera (turned away, dirt, blur, cut off) |
   | E | the year was read in some crops, but the vote dropped it (tie) |
   | F | the lecturer's label looks wrong, or something else (write it in `note`) |
   | W1 | wrong year: one digit misread (2031 ↔ 2037) |
   | W2 | wrong year: another number was taken as the year |
   | W3 | wrong year: other |
4. Count the codes per recording. Post **only the counts** in #134 (no years, no images, no file).
5. For the biggest cause, open a new issue with the fix to test. Likely candidates:
   - A big → "read the `date_stamp` box for the year" (parse rule to agree first: which formats appear?);
   - B big → better recognition (links to #133 task 1.4, the reader comparison);
   - E big → a year tie-break rule.
   Any fix becomes a new OCR file and is tested on the test bench like every other variant.

**Done when (2.2):** all missed and wrong rows of 13_44 and 14_43 have a code (the other three if time allows), the
counts are in #134, and the top fix is a new issue. **About 2–3 h, 1 person.**

## 5. Task 2.1: visual audit of the `?` years (2 people, analysis only)
The lecturer marked 172 years `?`, yet the operators filled most of those bottles. Question: **is a year actually
visible in the video for those bottles?**
1. The script also wrote `audit_<rec>_labeller_A.csv` and `..._labeller_B.csv`: the same 15 random `?` bottles per
   recording (fixed seed 134). The sheet deliberately has **no operator decision**: knowing it would bias you.
2. Each labeller works **alone** on their own sheet: open all crops of the bottle (all 3 cameras; the top video too if
   that recording has one) and fill:
   - `year_visible`: yes / no / unsure;
   - `where_seen`: print line / date stamp / collar / top view;
   - `note`: anything odd. Do **not** write the year itself.
3. Afterwards compare the two sheets: agreement = same answer for `year_visible`.
4. Only now look up the operator's decision for those bottles (from the logfile) and count:
   visible & filled, visible & pushed, not visible & filled, not visible & pushed.
5. Post the counts and the agreement in #134.

**This is analysis only.** The operator's decision may never be used inside a rule: the system cannot know it at the
line. **Done when (2.1):** counts + agreement in #134. **About 3 h, 2 people.**

## 6. Task 2.3: the year policy (bench + the lecturer's answer)
1. Add this variant to `configs/bench_variants.yaml` (Team6-SixthSense):
   ```yaml
   - name: candidate_unread_year_fill
     ocr: results/19_inspect/{rec}/ocr_band7_min1usc2a.csv
     classifier: none
     tare_votes: 2
     unread_year: fill
   ```
2. Run `python src/39_test_bench.py --name year_policy --machine "Mikheil's PC" --only candidate_unread_year_fill`.
   The baseline row must show mean F3 0.530 (if not, your files differ from Lama's: stop and tell her).
3. Expect: dangerous fills stay 0 (the year never causes them), and F3 probably goes **down** (our what-if: 0.514),
   because the operators pushed some bottles whose year is unreadable, and "fill" lets those through.
4. Write the decision in #134: keep "push" unless the bench passes gate rule 4 **and** the lecturer's answer
   (question 2 in [[06 Open questions for the lecturer]]) says an unreadable year is acceptable.

**Done when (2.3):** bench table + decision in #134. **About 1 h, 1 person.**

## 7. Never
- Never use 13_32 for anything.
- Never commit or post the review/audit files: they hold logfile years. Keep them outside the repo (`--out ../...`).
- Never write a year value in an issue or chat: counts only.
- Never use the operator's decision inside a rule.
- Every number you post states machine, commit and weights.

## Related
[[04 Flaws and root causes]] (flaw 8: requirement vs target) · [[06 Open questions for the lecturer]] ·
[[07 Rules and workflow]]
