# Issues for the final deadline (Sun 13 Dec): report, slides, code, reproducibility

Back to [[00 START HERE]]. Written Sat 12 Dec. **Everything is due Sunday 13 Dec** (13_32 report, slides, final code).
Each block below = one GitHub issue (title, labels, body). Suggested owners only: put your own name on the issue.
Rules for all: never use 13_32 to choose anything; no Primagaz images or logfile values in git, issues or chat; every
number states machine, commit and weights; only Lama merges to main ([[07 Rules and workflow]]).

## What happens on Lama's laptop today (for information, not an issue to pick)
1. Freeze PR #162 (14 photos per camera, at least 4 agreeing readings, reader on the GPU) → merge → tag `13_32-freeze`.
2. The 13_32 run, once, following `docs/RUN_13_32.md` (about 1.5 to 2 h).
3. Count-only summaries committed, tag `ws9-report`; numbers posted in the group as soon as they exist.
4. Results video on 13_32 (the 13_32 videos and results are only on that laptop).

## Order and timing
| When (Sat 12 → Sun 13) | Issues |
| --- | --- |
| Now, in parallel | I1 report skeleton · I2 slides skeleton · I3 README · I4 REPRODUCE · I6 issues tidy · I8 pins |
| After the tag `13_32-freeze` | I5 second-PC rerun of 13_32 |
| After the 13_32 numbers (afternoon) | numbers into I1, I2, I3, I4 |
| Evening / night | I7 code cleaning · I9 dashboard · final README pass |
| Sunday | final read-through, submit |

---

## I1 · 13_32 report (performance on the test recording)
**Labels:** report · **Suggested:** Mylene + Lina · **Estimate:** 3 h skeleton now + 1 h numbers after the run ·
**Needs:** any laptop; `docs/RUN_13_32.md` from PR #162.

**Why:** the lecturer's deliverable for 13 Dec: the 3 metrics on the unseen test recording, done honestly.

**Steps**
1. Structure (keep it short, numbers over words; lecturer feedback: WS2 "too long"):
   - the 3 metrics on 13_32 (dangerous fills, push F3, RMSdev) **next to push-everything**;
   - bottles seen by the system vs logfile rows (the WS9 remark, #136);
   - the frozen settings table (copy from `docs/RUN_13_32.md` section 0) and the freeze tag;
   - how the version was chosen: test bench, choose on 4 / score the 5th, the gate (0 dangerous, no tare > 0.5 kg off,
     F3 above push-everything everywhere, +0.01 held out);
   - the "tried and rejected" table (from `docs/RUN_13_32.md`): it shows the safety rule at work (e.g. the larger OCR
     model and single readings were rejected for dangerous fills);
   - weak spots (counts only, from the 12 Dec analysis of the 443 good bottles we push on the dev recordings): year not
     read 285 (no print line read in any camera 134, line read but no year 131, tie 20), tare not trusted 144 (too few
     agreeing readings 74, blocked by a disagreeing reading 42, nothing read 27), 75 % of cyan bottles wrongly pushed
     (their tare/year are on the collar, not on a printed line);
   - the honest limit: about 30 variants tried on the same 5 dev recordings, so the dev numbers are optimistic;
     13_32 is the real test;
   - next step: a reader trained on our own print (fine-tuning the recognition model on our print-line crops), and a
     collar/plate reader for cyan bottles.
2. Leave empty places for the 13_32 numbers; Lama posts them after the run.
3. Every number with machine, commit, weights.

**Done when:** the report has every section filled with the 13_32 numbers and was read once by someone else.

## I2 · Final presentation slides (two parts + who did what)
**Labels:** report · **Suggested:** Lina + Mikheil · **Estimate:** 4 to 5 h · **Needs:** any laptop.

**Why:** lecturer's tips (WS9): two clearly separate parts, one for the client and one for the lecturer; show who
focused on what; zoom in on weak spots; a results video on the test video.

**Steps**
1. Part 1, for Primagaz (plain language): the problem, what the system decides, the result on 13_32 (bottles filled
   safely, 0 dangerous fills if that holds), what it cannot do yet, what would make it better.
2. Part 2, for the lecturer: pipeline (track, sync, link, crops, print-line detector + reader, decision), how we test
   (held-out recordings, the gate, the test bench), the experiments and why most were rejected, the metrics on dev and
   13_32, code quality (tests, CI, reproducibility, issues).
3. One slide "who did what" (each person's main issues and PRs: use GitHub Insights → Contributors and the closed
   issues).
4. One slide on weak spots with the counts from I1 (photos may be shown in the presentation itself, never uploaded to
   a cloud drive or chat).
5. A slot for the results video (Lama, after the run).

**Done when:** both parts are complete with the 13_32 numbers and the team has seen the deck once.

## I3 · README: finish PR #159
**Labels:** docs · **Suggested:** Lina · **Estimate:** 1.5 h · **Needs:** any laptop.

**Steps:** apply Victor's 5 review points on #159 (old reader fails gate 1–3 on 13_15; no "frozen" wording until the
freeze is merged, then name the frozen version: 14 photos, at least 4 agreeing readings; `textband_no<rec>` for the dev
examples, `textband_all` only for 13_32; a short table "one line per script" so old pointers still lead somewhere; "WS8
version" instead of "WS8 report"). After the run, add the 13_32 numbers.
**Done when:** Victor's points are resolved, CI is green, Lama merges.

## I4 · REPRODUCE.md: finish PR #160
**Labels:** docs · **Suggested:** Lina or Mikheil · **Estimate:** 1 h · **Needs:** any laptop.

**Steps:** Victor's 3 points (`textband_no<rec>` for dev recordings; the 13_15 two-machine note also covers RMSdev 19
vs 28 g and the worst tare error; the deadline is 13 Dec); fix the PR description ("Refs #140", no #NEW); add the 13_32
commands from `docs/RUN_13_32.md` (14 photos, `--ocr-gpu`, `--tare-votes 4`).
**Done when:** CI green, Victor's points resolved, Lama merges.

## I5 · Second-PC rerun of 13_32 (reproducibility)
**Labels:** reproducibility · **Suggested:** Victor · **Estimate:** 30 min setup + 2 h computing · **Needs:** Victor's PC
(RTX 4080), the 13_32 download, Lama's model pack, the tag `13_32-freeze`.

**Steps**
1. `git fetch --tags && git checkout 13_32-freeze`.
2. Check the model fingerprints: `textband_all` SHA-256 starts with `d7f3590c42f3`, `nok_cv_320_final` with
   `f1b985118159b88a`, `primagaz_v1` with `704600770e2056a0` (`certutil -hashfile <file> SHA256`).
3. Put the 13_32 files where `docs/RUN_13_32.md` section 1 says, then run sections 3 to 6 exactly, with
   `--machine "Victor RTX 4080"`.
4. Post the count-only `summary.md` and every difference with Lama's run (bottles seen, fills, the 3 metrics). The GPU
   reading can differ slightly between GPUs: report it, don't change anything.
**Done when:** the summary and the comparison are in the issue.

## I6 · GitHub issues up to date
**Labels:** process · **Suggested:** Victor · **Estimate:** 45 min · **Needs:** GitHub only.

**Steps:** close what is done with a one-line result and the PR link (#136, #144, and the decisions in #133 tare,
#134 years, #135 classifier off, #137 top camera rejected); update #141 (plan review) and #154 (reader: tried GPU,
wider box, larger model → rejected for a dangerous fill; next step = a reader trained on our print); make sure every
open issue has an owner and a milestone. The issues count for points.
**Done when:** no stale issue, every open one has an owner.

## I7 · Code cleaning (night)
**Labels:** cleanup · **Suggested:** Victor + Lina · **Estimate:** 2 to 3 h · **Needs:** any laptop.

**Rule:** nothing on the 13_32 path changes after the freeze (steps 02, 11, 13, 14, 19, 34, 36, 39). A real bug there
is fixed in its own PR, the run is redone, and both numbers are reported.
**Steps:** the #139 list (results/README.md, the `importlib` loading in 27/30/31, the two tare ranges in 19 vs 23),
remove dead code outside the 13_32 path, keep tests and pyflakes green, delete merged branches on GitHub.
**Done when:** PR merged, CI green, nothing on the 13_32 path touched.

## I8 · Pinned requirements
**Labels:** reproducibility · **Suggested:** Mikheil · **Estimate:** 1 h · **Needs:** `pip_freeze_lama_laptop.txt`
(from the 4 Dec pack).

**Steps:** pin the packages of `requirements.txt` to the versions in Lama's freeze (the machine that made the
numbers); torch / torchvision as `2.14.1+cu130` / `0.29.1+cu130` with the PyTorch index note; rapidocr 3.10.0,
onnxruntime 1.32.0; check the CI still installs its own list.
**Done when:** CI green, Lama merges; #140 can close.

## I9 · Dashboard opens and shows the real decision
**Labels:** demo · **Suggested:** Mikheil · **Estimate:** 2 to 3 h · **Needs:** a laptop with the dev data (Mikheil's
pack).

**Steps:** from a fresh clone, run the README commands for the app and the dashboard; fix what breaks; per bottle show
push/fill, the push reason, tare and year from step 34's results; check on one dev recording. The 13_32 results video
itself is made on Lama's laptop after the run.
**Done when:** the app opens from a fresh clone and shows the decision per bottle; PR merged.

## I10 · After the test: is corrosion on the guard ring a real push signal? (dev recordings only)
**Labels:** analysis, report · **Suggested:** 2 people (e.g. Mikheil + Mylene) · **Estimate:** 1 to 1.5 h ·
**Needs:** the dev crops (Mikheil's pack) and the logfiles; never 13_32.

**Why:** on 13_32 we filled 3 bottles the operators pushed, although we read their tare and year exactly right and the
lecturer labelled them "ok". Two of the three show rust / peeling paint on the guard ring. If that is a real operator
reason, the dev recordings should show it too. This is post-test work: it goes in the report section "After the test
(not part of the 13_32 score)" and never changes the 13_32 number.

**Steps**
1. List the dev operator pushes with no visible reason in the labels (year valid, not visually NOK): 24 bottles over
   the 5 recordings ([[05 Data facts and what-if ceilings]]). Add a comparison group: 10 random operator-filled
   bottles per recording (50), fixed seed, mixed into the same list so labellers don't know which is which.
2. Each labeller alone, per bottle, looks at the crops of all 3 cameras: `rust_on_guard` yes / no / unsure,
   `other_damage` yes / no, note. Do not look at the operator's decision while labelling.
3. Compare the two labellers (agreement), then count: rust among the 24 unexplained pushes vs among the 50 fills.
4. Post the counts only in the issue. If rust is clearly more frequent among the pushes, that is the evidence for
   "a corrosion check on the guard ring" as a next step; if not, say so.

**Done when:** the counts and the agreement are in the issue and in the report's post-test section.

## Related
[[09 Plan to 6 December]] (the earlier plan) · [[10 Tare task guide (issue 133)]] · [[11 Unreadable years guide (issue 134)]]
