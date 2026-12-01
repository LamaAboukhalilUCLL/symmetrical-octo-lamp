# Rules and workflow

Back to [[00 START HERE]]. These apply to every teammate and to every Claude working for us.

## Honesty
- **A real solution, not metric gaming.** No rule whose only purpose is to raise a number. A change must hold on every
  recording, not just the one it was tuned on.
- **Test on data the model never saw.** Classifiers and detectors are tested leave-one-recording-out; settings are
  chosen on the other recordings.
- **13_32 is the test.** Never train, label, tune or choose anything on 13_32 (also not the 40 provided images named
  13_32). Settings are frozen before the run; it runs once. A bug found afterwards: fix, rerun, report both numbers.
- **Every number states machine, commit and weights.** A number without them is not used.
- **Report the baseline** (push every bottle) next to our numbers, and say what is uncertain.
- **Verify on images and data before claiming.** Look at the crops or video when a number looks surprising.

## Privacy (Primagaz data)
- Primagaz images and videos may be viewed locally only. **Never** in git, Discord, WhatsApp, a cloud drive or a
  published page.
- **No logfile values per bottle** in anything shared (git, chat, reports beyond what the lecturer asks). Counts and
  summaries are fine.
- Never commit `data/`, `runs/` or images from `results/`. Per-bottle results files stay local.

## Git workflow (repo Team6-SixthSense)
- **Only Lama merges to main.** Everyone works on a branch that is up to date with main, opens a PR and posts it.
- Unit tests run on every pull request (CI). Keep them green; add a test with every new rule.
- Check the GitHub issues before starting work; reference the issue in the PR.
- No AI attribution lines in commits or PRs.
- Canonical results come from **Lama's laptop** (all dev decisions were made there); a second PC repeats key runs as a
  reproducibility check.

## How to work with your Claude
- Give it this folder first ([[00 START HERE]]).
- Ask it to be critical and to check claims against files, not memory.
- Ask it to label every number with machine, commit and weights, and to keep Primagaz data local.

## Related
[[08 Where things are]] (files and scripts) · [[01 Project and pipeline]] (what the rules apply to) ·
[[04 Flaws and root causes]] (why the rules matter)
