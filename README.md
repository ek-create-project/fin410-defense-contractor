# Predicting Defense Contractor Financial Distress

FIN 410 – Data Mining & Machine Learning, Project 2
**Team:** Edward Kim (individual project)

## Problem
Contracting officers must judge whether a contractor can financially perform. Large defense contractors almost
never fail, so there are too few examples to learn from. This project trains a financial-distress model on the
broad universe of U.S. public companies and then applies it to defense and aerospace contractors.

**Question:** can financial-statement data that is public on the day a company files its 10-K (SEC EDGAR XBRL)
predict whether the company will suffer a distress event within the next 12 months?

**Distress label:** a firm-year is *distressed* if, within 12 months after its 10-K filing date, the company files
an 8-K reporting **Item 1.03 (its own bankruptcy)** or **Item 3.01 (a delisting notice for a financial reason:
share price below the minimum, equity shortfall, late 10-K/10-Q, trading suspension)**.

**Scope change from the proposal:** the proposal also planned text features from 10-K risk-factor sections.
With the professor's approval this was dropped, because processing that text was beyond the project's computing
and cost budget. The model uses financial-statement data only; market data is used in a secondary analysis.

## Data
| Source | Content | Access / license |
|---|---|---|
| [SEC EDGAR submissions API](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Company profile (SIC industry), filing history, 8-K item codes | Public, no key; U.S. government work (public domain) |
| [SEC EDGAR XBRL company-facts and frames APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Annual financial-statement values from each 10-K | Public, no key; public domain |
| Yahoo Finance via [`yfinance`](https://github.com/ranaroussi/yfinance) | Daily prices/volume (secondary analysis only) | Public, unofficial API; raw prices are not redistributed |

Data are frozen as of **2026-11-30**. The processed data set is committed in `data/processed/`, so the analysis
runs without any downloads. Only derived statistics from Yahoo Finance are committed (12-month return,
volatility, maximum drawdown, dollar volume, and monthly closes of defense/aerospace stocks).

| Frozen data set | Size |
|---|---|
| Companies in the SEC universe (reported total assets 2011–2025) | 15,180 |
| Firm-years (10-Ks filed 2012-01-01 to 2026-11-30, excluding financials, utilities and SPACs) | 64,739 from 9,530 companies |
| Firm-years with a known 12-month outcome (10-K filed by 2025-11-30) | 60,929 |
| Distressed firm-years | 4,738 (7.8%): 597 bankruptcy, 4,494 financial delisting notice |
| Defense / aerospace companies | 100 (909 firm-years) |
| Firm-years with Yahoo Finance market features (secondary analysis) | 34,038 |

| File | Content |
|---|---|
| `data/processed/firm_years.csv.gz` | One row per 10-K: financial-statement values as filed, labels |
| `data/processed/companies.csv` | Company profile: SIC industry, filer category, ticker, defense/aerospace and SPAC flags |
| `data/processed/events_8k.csv` | Every Item 1.03 / 3.01 8-K and how it was classified |
| `data/processed/market_features.csv.gz` | 12-month return, volatility, max drawdown, dollar volume before each 10-K |
| `data/processed/defense_prices_monthly.csv` | Monthly adjusted closes of defense/aerospace stocks |
| `data/processed/manifest.json` | Freeze date and the counts above |

**How the label was cleaned.** 8-K item numbers alone mislabel many companies. A bankruptcy 8-K counts only if
the company itself (not just a subsidiary) is a debtor. A delisting notice counts only if it is not tied to a
merger and describes a *financial* compliance failure; voluntary exchange transfers, deregistrations, governance
notices, warrant-only delistings and the 2021 wave of late filings caused by SPAC warrant-accounting restatements
are excluded. The text of the 8-K item section is used only to build the label; no filing text is a model input.
**Hand check of the label.** I read 40 randomly drawn events (counted and excluded) against the original 8-K
text (`results/tables/label_validation_sample.csv`, column `my_verdict`). The first version of the rules was right on
34 of 40 (85%). The 6 errors showed three rule problems, which were fixed before the final run:
(1) the merger rule excluded every delisting notice filed near a merger without reading it, so real price and
equity notices were dropped; now a notice in a merger window is excluded only if its text says the delisting is
caused by the merger; (2) exchange rule numbers (e.g. Nasdaq 5250(c) late report, NYSE American 1003(f)(v) low
price) and wording such as "have not yet filed our quarterly report" were not recognized; (3) Item 1.03 was
sometimes used for unrelated news (a reverse split), and the text reader sometimes picked up a cross-reference
("Item 1.03 ... is incorporated herein by reference") instead of the real section. After the fix all 40 sample
events are classified as I judged them (column `category_after_fix`). The fix added 478 distressed firm-years
(net), mostly price and equity notices that had been wrongly dropped.

**SPACs are excluded.** Special purpose acquisition companies (shells that hold IPO money in trust until they
merge with a private company) normally carry SEC code 6770 and are excluded with the financial companies. 97
SPACs filed under an operating industry code (e.g. FACT II Acquisition Corp. under "aircraft parts") are also
removed: name contains "Acquisition Corp/Co/Inc", "Merger Corp" or "Blank Check" and no revenue in any 10-K.
Their delisting notices reflect missed merger deadlines or too few shareholders, not failing businesses.

## Approach
1. **Features** (32, all public on the 10-K filing date): size (log assets, log public float), leverage,
   liquidity, profitability, cash flow, interest coverage, growth, loss flags, a distress event in the prior
   12 months, and industry group. Company attributes known only today (e.g. the SEC filer category) are not used.
2. **Time-based split:** train on 10-Ks filed 2012–2021, tune on 2022, test on 2023 – Nov 2025.
3. **Models:** Altman Z'' (traditional benchmark, no learning), logistic regression, random forest, gradient
   boosting (`HistGradientBoostingClassifier`). Settings chosen by average precision on the validation year.
4. **Decision threshold** chosen on the validation year to catch at least 80% of distressed firm-years, because a
   missed failure costs more than an extra review.
5. **Evaluation** on the test years: ROC-AUC and average precision (with 95% bootstrap intervals), precision,
   recall and F1; robustness checks; permutation feature importance.
6. **Application:** the best model, retrained on all labelled data, scores each defense/aerospace company's
   latest 10-K.

## Results
Test set: 12,399 firm-years from 10-Ks filed 2023 – Nov 2025, of which 14.1% were followed by distress.

| Model | ROC-AUC (95% CI) | Average precision (95% CI) | Recall* | Precision* | F1* | Flagged* |
|---|---|---|---|---|---|---|
| Altman Z'' (benchmark) | 0.753 (0.742–0.764) | 0.257 (0.244–0.270) | 0.911 | 0.207 | 0.338 | 62.1% |
| Logistic regression | 0.851 (0.842–0.861) | 0.511 (0.485–0.537) | 0.882 | 0.283 | 0.428 | 44.1% |
| **Random forest** (best on validation) | **0.909 (0.903–0.916)** | **0.604 (0.578–0.629)** | 0.921 | 0.383 | 0.541 | 33.9% |
| Gradient boosting | 0.908 (0.901–0.915) | 0.589 (0.564–0.614) | 0.909 | 0.374 | 0.530 | 34.4% |

\* At the threshold chosen on the 2022 validation year to catch at least 80% of distressed firm-years.
A random ranking would have average precision 0.141 (the base rate).

**Robustness (random forest vs Altman Z'', test ROC-AUC):** bankruptcy-only label 0.890 vs 0.751; firm-years with
no distress event in the prior 12 months 0.875 vs 0.726; model without the prior-distress feature 0.885;
companies with public float above $700M 0.877 vs 0.813; adding Yahoo Finance market features (on the
three-quarters of test firm-years that have prices) 0.931 vs 0.922 without. Full table: `results/tables/robustness_checks.csv`.

**Most important features** (permutation importance): a distress event in the prior 12 months, company size,
EBIT/assets, operating cash flow/assets, return on assets, public float, liabilities/assets.

**Defense/aerospace application.** In the test years the model (trained on 2012–2021 only) flagged all 14
defense/aerospace firm-years that were followed by distress, while flagging 40 of 186 in total. Nine of the 14
already had a distress event in the prior 12 months; the 5 first-time cases (Momentus, AgEagle, Terran Orbital,
AERWINS, New Horizon Aircraft) were all flagged too. On the latest 10-Ks, 7 of 64 defense/aerospace companies are on the
watch list (the riskiest 27% of all companies scored); all large prime contractors (Lockheed Martin, RTX,
Northrop Grumman, General Dynamics, L3Harris, Huntington Ingalls, Boeing) rank in the lowest-risk half.
See `results/figures/07_defense_current_risk.png` and `results/tables/defense_current_risk.csv`.

**Limitations.** Most positive cases are delisting notices at small companies, so the model is strongest at
spotting small-company distress; large-company distress is rare (73 test cases above $700M float). Precision is
modest: about three of five flags are false alarms. The test years had more distress than the training years, so
predicted probabilities in the riskiest group are too low (`05_calibration_best_model.png`). Defense companies are
identified by industry code plus a list of known contractors, which is imperfect.

## Reproduce
Requires **Python 3.13** (tested with 3.13.18) and about 1 GB of free disk space. No API keys are needed.

1. Clone the repository and enter it:
   ```bash
   git clone https://github.com/ek-create-project/fin410-defense-contractor.git
   cd fin410-defense-contractor
   ```
2. Create a virtual environment and install the pinned packages:
   ```bash
   python3.13 -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run everything (about 5 minutes):
   ```bash
   python run_all.py
   ```
   This executes `notebooks/02_analysis.ipynb` on the frozen data and rewrites `results/` (figures, tables,
   model). The numbers should match the table above and the committed `results/tables/test_metrics.csv`.
   Alternatively, open `notebooks/02_analysis.ipynb` in Jupyter and choose *Kernel → Restart & Run All*.
4. Quick check (about 1 minute; smaller tuning grids, fewer trees and bootstrap samples):
   ```bash
   python run_all.py --quick
   ```
   Results go to `results/quick/` and should match the committed files there.

**Re-downloading the data (optional, 60–90 minutes).** `python run_all.py --download` re-runs
`notebooks/01_data_collection.ipynb` first. The SEC asks every client to identify itself, so set an environment
variable with your name and email before running (it is read from the environment and never stored in the
repository): `export SEC_USER_AGENT="Your Name your.email@example.com"`. Because the SEC and Yahoo keep revising
their data, a re-download can change the numbers; the committed frozen data is what the reported results use.

All random seeds are fixed (`SEED = 42`, bootstrap and sampling seeds included) and all paths are relative to the
repository.

## Repository layout
```
run_all.py   single entry point (see Reproduce)
notebooks/   01_data_collection.ipynb (downloads; optional to re-run), 02_analysis.ipynb (all results)
data/        processed/ (frozen, committed)   raw/ (download cache, not committed)
results/     figures/, tables/, models/ from the full run;  quick/ from the quick run
ai_log/      prompts given to the AI coding agent, what it produced, what was kept and fixed
report/      written report
slides/      final presentation
```

## AI coding agent
The code was written with Claude Code under my direction; I set the goals, made the design decisions and
reviewed the results. The prompts, what the agent produced, and what I kept or changed are in `ai_log/`.
