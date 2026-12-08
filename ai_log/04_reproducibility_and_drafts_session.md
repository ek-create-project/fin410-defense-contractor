# AI-agent log — Session 4: README, reproducibility test, and reference drafts

**Agent:** Claude Code (cloud session)
**Date:** 2026-12-05

## Prompts given to Claude Code (in order)

1. "Yes, proceed with steps 1 and 2": (1) finish the README, (2) test the repository from a fresh clone.
2. Asked whether the code is truly reproducible, meaning the professor can run it **without editing any code**
   and get **the same numbers**, as the assignment requires.
3. Asked the agent to draft the report and slides as **reference drafts only**, to help me check that my own
   versions cover all the important details.
4. Asked what exactly I still have to do for each open item (label check, AI-log reflections, commits).
5. Asked whether I have to write four AI logs, then asked the agent to create this log.
6. Asked which written items I must put in my own words, and what to do with the label-check file once finished.
7. Asked what each category in the label-check sample means, and pointed out that row 29 (a delisting notice
   caused by a bankruptcy filing) looked misclassified.
8. Asked whether finding label errors means the notebooks must be redone (the model is trained on all non-financial
   companies, then applied to defense companies).
9. Uploaded my finished check (34 of 40 correct) and chose **Option A**: fix the label rules and rerun everything,
   rather than (Option B) only reporting the error rate as a limitation.

## What Claude produced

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

- **Label fix (Option A)**: changed the label rules in `01_data_collection.ipynb` (details in
  `02_data_collection_session.md`), reran both notebooks, and updated the README. Distressed firm-years went
  from 4,260 to 4,738. All 40 sample events now match my verdicts.
- **Effect on results**: the ranking of the models did not change. Random forest test average precision rose
  from 0.550 to 0.604 (Altman Z'' 0.236 to 0.257), ROC-AUC from 0.905 to 0.909. The defense look-back now has 14
  distress cases (MIND Technology added, an easy case with prior distress), all flagged; the same 5 first-time
  cases are caught and the same 7 companies are on the watch list.

## Problems found along the way

| Problem | How it was found | Fix |
|---|---|---|
| Notebook outputs changed slightly on every run (timestamps, timing column, warning text) | Fresh-clone comparison against GitHub | Removed timing output and the warning; re-runs are now byte-identical |
| My hand check found 6 of 40 sample events misclassified | Me, reading the 8-K texts | Rules fixed and data rebuilt (Option A) |
| The first rerun dropped 113 real bankruptcies: the text reader grabbed "Item 1.03 ... is incorporated herein by reference" instead of the real section | Agent, comparing old and new labels | Pick the mention followed directly by the item title; re-downloaded 776 filings |
| Two new phrases were too broad ("financial condition" in boilerplate, NYSE rule 802.01B also covering the 300-shareholder minimum) | Agent, reading samples of newly counted notices | Narrowed both; reran |
| README claimed SPACs had a 33% "distress" rate; that figure came from the old rules and is not computed in the notebooks | Agent, while updating numbers | Removed the number |
| Virgin Orbit was cited as a distress case the model "predicted," but its 10-K was filed two weeks **after** its bankruptcy filing | Agent, fact-checking examples while drafting the slides | README corrected: 9 of the 14 defense distress cases already had a distress event in the prior year; the honest test is the 5 first-time cases, all flagged (Momentus, AgEagle, Terran Orbital, AERWINS, New Horizon Aircraft) |

## What I kept / what I changed

- After I conducted my manual review of the 40 data points, I had the choice of two options: one option was where I could just cut my losses and report the 6 incorrect companies as a limitation. I chose to rebuild the data, despite the increased time. As a result, 478 distressed firm-years were added and the average precision rose from 0.550 to 0.604. 
   - Note: the manual review of the 40 companies was done in this session but was mainly for data collection (session 2). When I chose to rebuild the data, I was worried about how much reworking we had to do, especially because adjusting the labels would have downstream effects that could impact all of the deliverables and the results. 
- I double checked Claude on the reproducibility of the data, especially after the significant change we made. Claude reported that the “fresh-clone test” passed. However, I wanted to verify this was actually the case and prompted Claude with the wording from the directions and to double check. 
- Throughout the four sessions, Claude automatically uploaded logs to Github. I decided to keep Claude’s summary of the prompts I made and the results. I also chose to write the reflection portion myself so it would be my thoughts in my own words.
