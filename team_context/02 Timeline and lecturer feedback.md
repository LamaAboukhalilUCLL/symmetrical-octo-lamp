# Timeline and lecturer feedback

Back to [[00 START HERE]]. Lecturer comments come from the PDFs we got back (annotations) and from class.

| WS | Task | What we sent | Lecturer feedback (essence) |
| --- | --- | --- | --- |
| 1 | Strategy ([[Instructions for ws1 (submitted)]]) | 1-page strategy: 5 checks, push if unsure, split by bottle | "winners of the week" |
| 2 | Detect + track, performance criteria ([[Instructions for ws2 (submitted)]]) | 14-page report (public Petrogal video) | criteria "very good", good issue tracking; **too long**; crowded video not representative; label Primagaz data locally |
| 4 | Tracking on the Primagaz videos ([[Instructions ws4 (submitted)]]) | detector 189/189 bottles, one global id per bottle | missed small items = **input resolution, not model size**; "still 100% the same setup" |
| 5 | OK/NOK classifier + start OCR | 11 pages: per-bottle CV, AUC 0.84, 15/26 NOK | per-category deep dive appreciated; "show images of where it's wrong"; "what about the final 7?" |
| 6 | OCR vs the logfile, in numbers; think about ranking criteria | 2 pages: OCR benchmark dev/test, classifier backbones | **precision/recall wrong for a number** (5000 kg vs 5.2 kg); **Primagaz tare is the fill reference**, tolerance = dangerous fills > 500 g; logfiles merged from 2 logs, may be incomplete; missing tare ≠ always invalid; "dirty" = based on the provided OK/NOK pictures; **"No criteria yet to rank solutions?"**; "nice visualization", "good that you include a margin" |
| 7 | Lecture: OCR metrics, one ranking score | no submission; Lama built the scorecard (9 weighted criteria) after the lecturer said most teams forgot ranking criteria | – |
| 8 | Official metrics; test the current version on 13_44; 3 numbers + brief deltas; **max 1 page** ([[Instructions ws8 (submitted)]]) | **Submitted 29 Nov**, 1 page ([[GASS_WS8_Report_Sixth_Sense-1.pdf]]): 0 dangerous, F3 0.359, RMSdev 0 g; new reader as the improvement; ranking criteria since WS6 | (see WS9) |
| 9 (1 Dec) | Practice ranking on 13_44; 13_32 released | – | Ranking "for what it is worth": we are 8th of 14 ([[03 Metrics, WS8 result and WS9 ranking]]). **Only 154 bottles are in the 13_44 video**; teams that reported 156 did not compare what their algorithm saw with the video. "Compare what the algorithm did vs what is in the video." Our follow-up: [[04 Flaws and root causes]], [[06 Open questions for the lecturer]] |

## WS9 class notes (1 Dec, taken by Lina)
- The real test is unseen data: 13_32. **Do not fine-tune on 13_32 and do not iterate over it** (it would become a
  validation set).
- Measure against the actual value: RMSdev shows how far you are from it. Be critical of a "lazy" model.
- "Lazy reference pusher" for Primagaz = push everything (no ground truth needed): the reference for F3.
- Presentation: **two clearly separate parts, one for the client and one for the lecturer**; show **who focused on
  what**, so the lecturer can ask the right person.
- **Make a video of your results on the test videos**; everyone must be able to rerun it reproducibly.
- **Zoom in on the weak spots** to show where improvement is possible.
- **GitHub issues count for points:** use them and keep them up to date. **Keep README.md updated.**
- Plan that follows from this: [[09 Plan to 6 December]].

## Deadlines ahead
- **6 Dec:** report on 13_32 performance.
- **8 Dec:** podium (final ranking, on 13_32).
- **9–16 Dec:** final presentations (slots on Toledo, first come first served). Report + slides are due **one week
  before your slot**: a 9 Dec slot means 2 Dec.

## Class notes from teammates (WS8)
WS8 report max 1 page · RMSdev over the filled bottles only · a demo is expected in the presentation · code quality and
GitHub insights count · CPU and speed matter (real time not required for the benchmark).

## Lessons from the feedback, applied
- Keep reports short and numeric (WS2 "too long").
- Report errors as distances (kg, g), not precision/recall, for numbers (WS6): see [[03 Metrics, WS8 result and WS9 ranking]].
- Always show the baseline and the margin/uncertainty (WS6).
- Check what the system actually saw against the logfile (WS9): see [[05 Data facts and what-if ceilings]].
- Ranking criteria (WS6 "no criteria yet?"): the scorecard, then the official metrics: see [[01 Project and pipeline]].
