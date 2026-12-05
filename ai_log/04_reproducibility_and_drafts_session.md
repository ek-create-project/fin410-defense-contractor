# AI-agent log — Session 4: README, reproducibility test, and reference drafts

**Agent:** Claude Code (cloud session)
**Date:** 2026-12-05

## Prompts I gave the agent

1. "Yes, proceed with steps 1 and 2": (1) finish the README, (2) test the repository from a fresh clone.
2. Asked whether the code is truly reproducible, meaning the professor can run it **without editing any code**
   and get **the same numbers**, as the assignment requires.
3. Asked the agent to draft the report and slides as **reference drafts only**, to help me check that my own
   versions cover all the important details.
4. Asked what exactly I still have to do for each open item (label check, AI-log reflections, commits).
5. Asked whether I have to write four AI logs, then asked the agent to create this log.

## What the agent produced

- **`README.md`**: problem, scope change approved by the professor, data sources/sizes/licenses, label
  cleaning, SPAC exclusion, approach, results table with confidence intervals, robustness, defense application,
  limitations, and step-by-step reproduction instructions.
- **`run_all.py`**: a single entry point. `python run_all.py` runs the full analysis (~4 min);
  `--quick` runs a reduced version (~30 s) into `results/quick/`; `--download` optionally re-runs data collection.
- **Fresh-clone test**: cloned the repository from GitHub into an empty folder, created a new Python 3.13
  environment, installed `requirements.txt`, ran the full and quick versions, and compared every output file
  with the committed version. Small run-to-run differences (execution timestamps, a timing column, a warning
  message containing a process number) were removed; after that a re-run changed zero files.
- **Answer on reproducibility**: no code edits are needed and seeds are fixed, so the same setup gives
  identical files. Remaining risks it named: the pinned packages need Python 3.13, and only Linux was tested
  (other operating systems may differ in the last decimal places or figure pixels, not in reported results).
- **Reference drafts** (not committed; for my own use): a 4-page report (PDF and Markdown) and a 13-slide
  PowerPoint deck with speaker notes. My own report and slides go in `report/` and `slides/`.
- A breakdown of my remaining tasks.

## Problems found along the way

| Problem | How it was found | Fix |
|---|---|---|
| Notebook outputs changed slightly on every run (timestamps, timing column, warning text) | Fresh-clone comparison against GitHub | Removed timing output and the warning; re-runs are now byte-identical |
| Virgin Orbit was cited as a distress case the model "predicted," but its 10-K was filed two weeks **after** its bankruptcy filing | Agent, fact-checking examples while drafting the slides | README corrected: 8 of the 13 defense distress cases already had a distress event in the prior year; the honest test is the 5 first-time cases, all flagged (Momentus, AgEagle, Terran Orbital, AERWINS, New Horizon Aircraft) |

## What I kept / what I changed

*(Edward to complete: e.g. whether I accepted the Python 3.13 requirement, how I used the reference drafts
for my own report and slides, and what I think of the Virgin Orbit correction.)*
