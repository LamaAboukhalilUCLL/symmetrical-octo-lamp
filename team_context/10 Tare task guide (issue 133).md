# Tare task guide (issue #133): read and trust more tares

Back to [[00 START HERE]] · plan: [[09 Plan to 6 December]] · numbers: [[05 Data facts and what-if ceilings]].
Written 3 Dec for whoever takes #133 (first: Mylene). Read it fully once before writing code.

## 1. The idea in one paragraph
Every bottle we fill gets AI tare + 15 kg. If our tare is **too high**, the bottle gets too much gas: more than 500 g
too much is a **dangerous fill** (counts 3× in the ranking). If our tare is **too low**, the bottle gets too little
gas: that only raises **RMSdev** (counts 1×). When we do not trust the tare, we **push** the bottle: safe, but every
good bottle pushed lowers **F3** (counts 2×, and it is our whole gap: see [[03 Metrics, WS8 result and WS9 ranking]]).
So the job is: **trust the tare on more bottles, without ever trusting a tare that is too high.**

## 2. What the system does today (step 19, function `vote`)
1. Per bottle we have about 21 crops: 7 frames × 3 cameras (front, back_left, back_right).
2. The print-line reader (step 36) reads a tare per crop, rounded to one decimal (`10.66` becomes `10.7`). Many crops
   read nothing.
3. `vote()` takes the **most frequent exact value** (e.g. `"10.8"` read 4 times) with `--unique` (a tie = no tare).
4. The **camera vote** then checks two things (`--min-cameras 2 --unanimous-tare`):
   - the crops that read that exact value come from **at least 2 different cameras**, and
   - **no crop of the bottle reads any other value** (one dissenting crop kills the tare).
5. If either check fails: no trusted tare → the bottle is pushed ("tare not trusted").

The voted result is saved per recording as `results/19_inspect/<rec>/ocr_band7_min1usc2a.csv`
(`_min1usc2a` = min 1 vote, unique, sticker rule, 2 cameras, all agree).

## 3. Why it is too strict (measured)
- We trust the tare on about 1 in 3 bottles where a human can read it (new reader).
- In our 29 Nov analysis of operator-filled bottles with a readable year, the bottles without a trusted tare split
  into: **frames disagree** (most of those readings were right), **one camera only** (almost all right),
  **one frame only**, and **nothing read**.
- Typical case: the three cameras read `10.6`, `10.7`, `10.7`. Today that is a disagreement → push. In reality it is
  one tare read with a 100 g wobble.

## 4. What to build (task 1.1): three new options in `vote()`, defaults = today
Work on a branch `issue-133-tare-options` made from current main. Add two CLI options to step 19 and pass them to
`vote()`:

| Option | Values | Meaning |
| --- | --- | --- |
| `--tare-tolerance T` | 0 (default), 0.1, 0.2, 0.3 kg | readings within T kg of each other count as **agreeing** |
| `--tare-pick` | `mode` (default), `lowest`, `median` | which value we give when agreeing readings differ |
| `--min-cameras` | 1 or 2 (exists already) | how many cameras must be among the agreeing readings |

### Exact rule per bottle (write it like this)
1. Readings = the numeric tares of all crops of the bottle (ignore crops that read nothing), with their camera.
2. For every distinct reading value `c`: its **agreeing set** = all readings with |reading − c| ≤ T.
3. The **winner** `c*` = the value with the largest agreeing set. With `--unique`: if another value with an equally
   large agreeing set lies **more than T** away from `c*`, it is a real tie → no tare.
4. **Cameras check:** the agreeing set of `c*` must contain at least `--min-cameras` different cameras.
5. **Unanimous check** (`--unanimous-tare`): **no** reading of the bottle may lie more than T away from `c*`.
6. **Value given:**
   - `mode`: `c*` (at T = 0 this is exactly today's most frequent value);
   - `lowest`: the smallest value in the agreeing set;
   - `median`: `statistics.median_low` of the agreeing set (the lower middle value: never rounds up).
7. Votes = the size of the agreeing set.

**At T = 0 with `mode`, the output must be identical to today.** That is your first test.

### Why `lowest` is the safe choice
If two cameras read `10.6` and `10.8`, the true tare is probably one of them. Giving `10.6`: at worst 200 g too little
gas (underfill, only RMSdev). Giving `10.8`: at worst 200 g too much. Too much is the dangerous direction, so when in
doubt we give the lower value. **But `lowest` does not help when all readings are too high**: one camera reading a
15.x tare as 18.x in two consecutive frames is still 18.x. That is exactly why `--min-cameras 2` exists. Expect the
1-camera variants to fail the gate on at least one recording; that is the gate doing its job.

### File names
Extend `vote_suffix()` so a new option adds a part and the defaults add nothing (old file names must not change):
`_t<T><pick letter>` with L = lowest, M = median, e.g. `ocr_band7_min1usc2a_t0.2L.csv`. At T = 0 and `mode`: no part.

### Unit tests (in `tests/test_19_ocr_vote.py`, made-up readings, no Primagaz data)
1. T = 0, `mode`: same output as today on every existing test case (regression).
2. `10.6` (back_left) + `10.7` (front), T = 0.1, 2 cameras → trusted; `lowest` gives 10.6, `median` gives 10.6.
3. `10.8` ×2 (two cameras) + one `18.8`, T = 0.3, unanimous → no tare (the dissent is far away).
4. `10.8` ×3 all from back_right, `--min-cameras 2` → no tare; with `--min-cameras 1` → 10.8.
5. Two far clusters, `10.8` ×2 and `15.6` ×2, `--unique` → no tare (real tie).
6. `vote_suffix`: defaults → unchanged; T 0.2 + lowest → `..._t0.2L`.
Run all tests (`python -m unittest discover -s tests`) and pyflakes before the PR.

**Done when (1.1):** options exist, defaults give identical files, the 6 tests pass, PR open.

## 5. Run the grid (task 1.2) on the canonical machine
The numbers that count come from **Lama's laptop** (all dev results are made there), so run 1.2 there, or ask Lama.
1. Revote the 5 recordings for each combination (no OCR is rerun, it takes seconds per file):
   - T ∈ {0.1, 0.2, 0.3} × pick ∈ {lowest, median} × cameras ∈ {1, 2} = 12 combinations, plus the baseline.
   - Command per recording and combination:
     `python src/19_inspect_bottles.py --name <rec> --revote --tag band7 --unique --keep-parsed --sticker-needs-year --unanimous-tare --min-cameras <1|2> --tare-tolerance <T> --tare-pick <lowest|median>`
2. Add one variant per combination to `configs/bench_variants.yaml`, same as `candidate` but with the new OCR file:
   ```yaml
   - name: tare_t0.2_lowest_c2
     ocr: results/19_inspect/{rec}/ocr_band7_min1usc2a_t0.2L.csv
     classifier: none
     tare_votes: 2
     unread_year: push
   ```
   (with 1 camera the suffix has no `c2`: `ocr_band7_min1usa_t0.2L.csv`).
3. Run the bench: `python src/39_test_bench.py --name tare_grid --machine "Lama's laptop"`.
4. Read the result:
   - **Overview:** which variants pass gate 1–3 on all 5 recordings (0 dangerous, no tare > 0.5 kg off, F3 above
     push-everything)?
   - **Choose on 4, score the 5th:** which variant wins, and how often?
   - **Gate rule 4:** held-out mean F3 must be **≥ 0.540** (baseline 0.530 + 0.01), no recording more than 0.02 lower.
5. Paste the overview + choose-on-4 tables into #133.

**Done when (1.2):** the tables are in the issue with a clear verdict: "variant X passes rule 4" or "nothing beats
the baseline".

## 6. Check the risky fills (task 1.3)
For the winning variant only (on Lama's laptop: the crops are local):
1. List every bottle it **fills** whose tare is more than 100 g off the true tare (35's `flags.csv` lists > 500 g;
   for > 100 g compare `AI_tarra` with `tarra` in the per-bottle table of step 34/35).
2. For each, open the per-crop readings (`results/19_inspect/<rec>/ocr_crops_band7.csv`) and the crops
   (`results/14_crops/<rec>_ocr_full7/`) and write down **why**: one wrong digit, a sticker value, a date read as a
   tare, two bottles mixed (#131)…
3. Count the causes in the issue (no images, no logfile values: only counts and causes).
4. A cause that repeats becomes a new unit test or a new issue.

**Done when (1.3):** the cause list is in #133 and nothing in it is a risk of a dangerous fill.

## 7. Never
- Never use 13_32, not even to "check".
- Never choose an option on one recording: the bench chooses on 4 and scores the 5th.
- Never change the defaults: today's files and numbers must stay reproducible.
- Never compare with the true tare inside the rule (the system cannot know it at the line).
- No Primagaz images or logfile values in git, the issue or chat.

## Related
[[04 Flaws and root causes]] (flaw 2: the trust rule is stricter than the ranking needs) ·
[[06 Open questions for the lecturer]] (question 4: is a small tare error acceptable?) · [[07 Rules and workflow]]
