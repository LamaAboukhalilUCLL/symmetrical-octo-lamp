# Flaws and root causes (critical analysis, 1 Dec)

Back to [[00 START HERE]]. Numbers come from [[05 Data facts and what-if ceilings]].

## Root cause in one chain
On 13_44 a human can read the tare on 140 bottles. We trusted the tare on 31 (22%). We fill only when year and tare
are both read: that was true for 28 of the 126 bottles where a human can read both. So we filled 24; the leaders fill
about 85. That gap is our F3 rank 12, and F3 counts double.

## Flaws, biggest first
1. **Strategy never re-derived for F3.** "Push if unsure" (WS1) was kept after the WS8 metrics (17 Nov). With only
   4.5–8% of bottles pushed by operators, F3 rewards filling most good bottles. We perfected the metrics where we
   cannot stand out (dangerous fills: shared by 12–13 teams; RMSdev: weight 1) and starved the one where teams spread
   out (F3: weight 2).
2. **Tare trust rule stricter than the ranking needs.** 31 of 31 trusted tares exact = 100% precision at 22%
   coverage. "2 crops must agree" cut correct tares by 38% already in WS6 (150 → 93 on dev); the camera vote cut fills
   again (289 → 184). The ranking tolerates errors under 500 g (leaders: RMSdev 46 g with ~3.5× our fills).
3. **The weak reader stayed too long.** From WS6 (8 Nov) we read with EasyOCR on crops shrunk to 640 px, with tare
   recall 19–30%, and we knew it. The text-band detector was written into issue #108 on 11 Nov and built on
   28–29 Nov: 17 days lost on the actual bottleneck.
4. **The print is often readable, the reader fails.** In the videos, many bottles pushed for "tare not trusted" show
   a sharp, readable print line in two cameras. The lecturer could read the tare on 79% of bottles; we trust 23% (old
   reader) / 34% (new reader).
5. **Parser bug: two-decimal tares.** The current reader's pattern accepts exactly one decimal ("10.6"); a tare
   printed as "10.66" is never read (0 of 31 such bottles). Fixed in the new reader (21 of 31).
6. **Unused top camera.** Each recording has a 4th camera looking down on the bottle, where the year is often visible.
   The pipeline uses 3 cameras. (A WS6 trial read years 98–100% correctly when it read, but on 16–24% of bottles.)
7. **We score logfile rows, not bottles.** The logfile continues after the video stops (rows with year 1900 or a
   last bottle that never appears): 8 phantom rows over the 5 recordings, each given a "no decision → push". Our
   tracker had the right count all along (e.g. 154 on 13_44). The lecturer flagged this at WS9.
8. **Requirement vs target never checked.** We push every bottle whose year we cannot read, because the brief requires
   a readable year. But F3 measures what the operators did, and they filled 149 of 178 bottles whose year even the
   lecturer could not read. Today the tare blocks first; with better reading this becomes the next limit.
9. **Some operator pushes caught for the wrong reason.** On 13_44, 2 of the 7 operator pushes have a readable, valid
   year and tare and no visible defect. We pushed them only because we failed to read the year. A better reader will
   fill them and lose recall.
10. **Effort spent away from the bottleneck.** Classifier deep-dives (backbones, ensembles, dirt labels, held-out
    models): on 13_44 the classifier catches 1 of 7 operator pushes for 19 false pushes. Scorecard: superseded 4 days
    after it was finished. Clean-up, CI, repro and dashboard issues: useful for code quality and the demo, not for
    the ranking.
11. **Late, inward-looking benchmark.** Metrics announced 17 Nov; our first WS8 benchmark ran 28 Nov. We never
    estimated what other teams would reach, and assumed they would make dangerous fills.
12. **Team process.** Reader work happened in the last 72 hours; the 11 Nov issue list (#104–#110) was mostly
    process; everything went through Lama and many messages made steering hard.
13. **Claude's own mistakes** (Lama's assistant): pushed the safety/rigour line without weighing its F3 cost; spent
    time on documents and page polish instead of the reader; claimed the year question was an F3 lever and had to
    retract it; missed the 154/156 issue although "no decision: 2" was in our own summaries.

## What the videos showed (13_44)
- The video ends with the last tracked bottle in view; the 2 extra logfile rows have no bottle.
- The 7 operator pushes: 2 expired, 1 old grey bottle type (caught by the classifier), 2 with nothing readable,
  2 with readable valid year and tare and no visible defect.
- Bottles pushed for "tare not trusted" often show the full print line ("TARE …KG year …") sharply.

## Strengths to keep
- Tracking and sync: exact bottle counts, 153 of 154 bottles seen in all 3 cameras on 13_44.
- No dangerous fills; every trusted tare exact; same result on two machines.
- Honest tests: every model tested on recordings it never saw; settings frozen before the test.
- The new reader exists and fills 72% more bottles on held-out recordings with 0 dangerous fills.

## Related
[[03 Metrics, WS8 result and WS9 ranking]] (the ranking these flaws explain) · [[05 Data facts and what-if ceilings]]
(the numbers) · [[06 Open questions for the lecturer]] (what we need answered before fixing) ·
[[01 Project and pipeline]] (the steps involved) · [[07 Rules and workflow]] (rules any fix must respect)
