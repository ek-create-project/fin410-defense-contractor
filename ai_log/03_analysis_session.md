# AI-agent log — Session 3: analysis notebook and SPAC exclusion

**Agent:** Claude Code (cloud session)
**Dates:** 2026-12-04 to 2026-12-05

## Prompts I gave the agent

1. Told the agent my professor approved dropping the 10-K risk-factor text (too costly in computing and money),
   and asked it to explain what it had done so far, the purpose of each step, and the next steps.
2. "Yes, commence build with 02 analysis.ipynb"
3. Asked for more information before deciding two questions the agent raised: (a) whether FACT II Acquisition
   Corp. is really a defense company, and (b) what the "watch list" and its cut-off in the defense chart mean.
4. Asked whether removing FACT II meant redoing the analysis notebook, and **why a SPAC should stay in the
   training data at all if it is not an operating company**. Decided to keep the current watch-list rule.
5. "Let's make sure we update the deliverables of that change. Let's go ahead and exclude the SPACs."

## What the agent produced

- `notebooks/02_analysis.ipynb`: data understanding, 32 point-in-time features, time split (train 2012–2021,
  validate 2022, test 2023–Nov 2025), Altman Z'' benchmark, logistic regression, random forest, gradient
  boosting, tuning on the validation year, test metrics with bootstrap confidence intervals, robustness checks,
  feature importance, and the defense/aerospace application. `QUICK=1` runs it in about a minute.
- A check that two full runs give identical result files (only a timing column and 1e-16 rounding differed;
  both removed).

## Problems found along the way

| Problem | How it was found | Fix |
|---|---|---|
| Filer category (e.g. "smaller reporting company") is today's status, not the status at filing time | Agent, while choosing features | Not used as a feature (would leak the outcome) |
| Honeywell counted as distressed: "par value **$1.00** per share" matched the bid-price rule | Agent, reviewing defense cases | Remove par-value text before matching |
| Eve Holding: only its SPAC warrants were delisted | Agent | Ignore warrant-only sentences |
| 207 late-filing notices in Q2 2021 from the SEC statement on SPAC warrant accounting | Agent, counting late-filing notices by quarter | Late filings caused by warrant restatements do not count |
| FACT II Acquisition Corp. (a SPAC) on the defense watch list | Agent flagged it; **I asked why any SPAC should be in the training data** | Excluded all 97 SPACs filed under operating industry codes (214 firm-years, 33% "distress" rate) |

## Effect of the SPAC exclusion (test set, random forest)

| | Before | After |
|---|---|---|
| ROC-AUC | 0.903 | 0.905 |
| Average precision | 0.545 | 0.550 |
| Defense companies on watch list | 8 of 65 | 7 of 64 |

## What I kept / what I changed

*(Edward to complete.)*
