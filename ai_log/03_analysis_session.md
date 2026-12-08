# AI-agent log — Session 3: analysis notebook and SPAC exclusion

**Agent:** Claude Code (cloud session)
**Dates:** 2026-12-04 to 2026-12-05

## Prompts given to Claude Code (in order)

1. Told the agent my professor approved dropping the 10-K risk-factor text (too costly in computing and money),
   and asked it to explain what it had done so far, the purpose of each step, and the next steps.
2. "Yes, commence build with 02 analysis.ipynb"
3. Asked for more information before deciding two questions the agent raised: (a) whether FACT II Acquisition
   Corp. is really a defense company, and (b) what the "watch list" and its cut-off in the defense chart mean.
4. Asked whether removing FACT II meant redoing the analysis notebook, and **why a SPAC should stay in the
   training data at all if it is not an operating company**. Decided to keep the current watch-list rule.
5. "Let's make sure we update the deliverables of that change. Let's go ahead and exclude the SPACs."

## What Claude produced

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

*Note: the table numbers are from before the label fix from reviewing the 40 random cases (final ones are in ai_log 4)

## What I kept / what I changed

- The biggest thing I changed in this session involved the data we were including in the training set. Claude flagged FACT II Acquisition Corporation as a special purpose acquisition company (SPAC), basically a shell company, and recommended that it should be removed from the list of defense companies but kept in the training data like any other company. This last bit confused me, I thought that since it was only a shell company, it should be removed from the training data because its data would be different from actual companies and introduce superfluous noise. It was a good thing I pushed back on this because it helped us detect additional data points that were overlooked. In the end, I decided to exclude the SPACs from the list of defense companies and the training data, to clarify the way we defined a “defense contractor” to not include shell companies, and to update all the deliverables. This showed that Claude only saw this as a single-company problem with limited impact, so I had to think about how this could impact what information we were putting into the training-data population. 
- Word specificity was also an important factor here.
   - When I made the decision to exclude SPACs, I specifically directed Claude to update the “deliverables,” meaning all of the things I was expected to turn in: the README, the report, etc. Before I specified “deliverables,” Claude had said it would update the “code,” which got me concerned that Claude was interpreting the code as the only thing that needed fixing. I deliberately chose to use the word “deliverables” to prompt Claude to fix all of the items, not just the code.
