# Sixth Sense: team context (start here)

Last updated: 2026-12-01 (after WS9). Maintained by Lama. Team 6 "Sixth Sense": Lama, Mylene, Lina, Mikheil, Victor.
Course: AI Applications (UCLL), use case Primagaz GASS (gas bottle sorting).

## How to use this with your own Claude
Give your Claude this folder before you ask it anything about the project:

> Read every note in `team_context/`, starting with `00 START HERE.md`. Treat it as the shared project context.
> Follow the rules in `07 Rules and workflow.md`. Be critical, check claims against the data, and say when you are unsure.

## The situation in six lines
- **WS8 is submitted** (29 Nov, one page): see [[Instructions ws8 (submitted)]] and the page itself,
  [[GASS_WS8_Report_Sixth_Sense-1.pdf]].
- On the 13_44 practice ranking (WS9, 1 Dec) we were **8th of 14** (weighted score 45): [[03 Metrics, WS8 result and WS9 ranking]].
- Our safety numbers are perfect (0 dangerous fills, RMSdev 0 g), but so are most teams' on dangerous fills.
- **Push F3 is our whole gap** (0.36, rank 12; leaders 0.50–0.54). The cause is reading coverage: we trust the tare on
  about 1 in 5 bottles where a human can read it: [[04 Flaws and root causes]].
- The final ranking is on the test recording **13_32** (report 6 Dec, podium 8 Dec). It has not been run yet.
- A newer reader (print-line detector + RapidOCR + camera vote) exists and fills 72% more bottles on held-out tests:
  [[01 Project and pipeline]].

## Notes
1. [[01 Project and pipeline]]: the task, the recordings, the pipeline steps, the two readers
2. [[02 Timeline and lecturer feedback]]: every workshop, what we sent, what the lecturer said, deadlines
3. [[03 Metrics, WS8 result and WS9 ranking]]: the 3 metrics, our numbers, the class ranking
4. [[04 Flaws and root causes]]: what went wrong and why (critical, numbers included)
5. [[05 Data facts and what-if ceilings]]: the measured facts behind the analysis
6. [[06 Open questions for the lecturer]]: what we still need answered
7. [[07 Rules and workflow]]: honesty, privacy, git workflow, how to report numbers
8. [[08 Where things are]]: scripts, files, models, runbook
9. [[09 Plan to 6 December]]: the 8 points, every task with hours and people, the gate, the timeline
10. [[10 Tare task guide (issue 133)]]: step-by-step guide for the tare work (the main F3 lever)
11. [[11 Unreadable years guide (issue 134)]]: step-by-step guide for the year work, with `tools/year_review.py`
12. [[12 Issues for the final deadline (13 Dec)]]: the tasks to pick for Sat 12 to Sun 13 Dec, with estimates

## Assignment instructions in this vault
[[Instructions for ws1 (submitted)]] · [[Instructions for ws2 (submitted)]] · [[Instructions ws4 (submitted)]] ·
[[Instructions ws8 (submitted)]]. (ws5 and ws6 stay local only: they contain private OneDrive links.)

## What is NOT in this folder (on purpose)
No Primagaz images or video, no logfile values per bottle, no lecturer slides, no personal assignments.
Only counts and summaries. Keep it that way: see [[07 Rules and workflow]].
