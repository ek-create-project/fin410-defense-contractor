**README**

**README.md** — project title, team members, the problem, the dataset (source link, size, license), the approach, the final results (a table of your main numbers), and **step-by-step instructions to reproduce everything from a fresh clone**.

Project Title: Predicting Defense Contractor Financial Distress

Team members: Edward Kim

**Problem:** 

Contracting officers are authorized government agents that hold a warrant to enter into contracts on behalf of the government. Given their responsibility of spending taxpayer money, part of a contracting officer’s job includes verifying that a contractor can financially perform. Thus, this project aims to use publicly available financial performance to predict if a defense company will experience distress in the near-future. 

One notable complication is that the large, legacy defense companies – Lockheed Martin, Raytheon, Northrop Grumman, etc – rarely fail, which severely limits the amount of information to learn from and base predictions on. The model this project will construct will be trained on public American companies across the entire market, not just the defense sphere, and then applied specifically to defense/aerospace contractors. 

The central question this exercise explores is: Can financial-statement data published by a company via its 10-K form help predict whether the company will experience a distress event within the next 12 months?

**Dataset:**

\*\*\*In the initial proposal, I planned to analyze text features from 10-K risk-factor sections alongside the SEC EDGAR and Yahoo Finance information. However, processing the text would be prohibitively costly in terms of budget, time, and computing capability, so I dropped the 10-K risk factor text after getting approval from Professor Yu. 

| Source | Content | Access / license |
| ----- | ----- | ----- |
| [SEC EDGAR submissions API](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Company profile (SIC industry), filing history, 8-K item codes | Public, no key; U.S. government work (public domain) |
| [SEC EDGAR XBRL company-facts and frames APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Annual financial-statement values from each 10-K | Public, no key; public domain |
| Yahoo Finance via [yfinance](https://github.com/ranaroussi/yfinance) | Daily prices/volume (secondary analysis only) | Public, unofficial API; raw prices are not redistributed |

\*The dataset was frozen on November 30, 2026\. 

| Frozen data set | Size |
| ----- | ----- |
| Companies in the SEC universe (reported total assets 2011–2025) | 15,180 |
| Firm-years (10-Ks filed 2012-01-01 to 2026-11-30, excluding financials, utilities and SPACs) | 64,739 from 9,530 companies |
| Firm-years with a known 12-month outcome (10-K filed by 2025-11-30) | 60,929 |
| Distressed firm-years | 4,738 (7.8%): 597 bankruptcy, 4,494 financial delisting notice |
| Defense / aerospace companies | 100 (909 firm-years) |
| Firm-years with Yahoo Finance market features (secondary analysis) | 34,038 |

| File | Content |
| ----- | ----- |
| data/processed/firm\_years.csv.gz | One row per 10-K: financial-statement values as filed, labels |
| data/processed/companies.csv | Company profile: SIC industry, filer category, ticker, defense/aerospace and SPAC flags |
| data/processed/events\_8k.csv | Every Item 1.03 / 3.01 8-K and how it was classified |
| data/processed/market\_features.csv.gz | 12-month return, volatility, max drawdown, dollar volume before each 10-K |
| data/processed/defense\_prices\_monthly.csv | Monthly adjusted closes of defense/aerospace stocks |
| data/processed/manifest.json | Freeze date and the counts above |

**Labeling:**

Going off just the 8-K item number initially led to a lot of mislabels. For example, Item 3.01 can be issued to a company if for transferring exchanges, an irrelevant event concerning distress. I had to rework and clarify what cases of Items 3.01 and 1.03 actually were a qualifying distress event. From this, I was able to narrow down the cases: Item 1.03, bankruptcy, counts as a distress event if the company itself and not one of its subsidiary files for bankruptcy; Item 3.01, a delisting notice, counts if it is not for a merger and describes a financial compliance failure. The latter excludes voluntary exchange transfers, deregistrations, governance notices, warrant-only delistings and the 2021 wave of late filings caused by SPAC warrant-accounting restatements are excluded. SPACs are excluded from the data entirely. The text of the 8-K item section was only used to clarify the label definitions and was not used as part of the model’s training data. 

Manual review: 40 randomly selected events were manually reviewed against their original 8-K text for verification. 6 errors were discovered in the label classification that were indicative of general problems in the rule definition. After redoing the labels, the 40 events matched the manual review and rerunning the notebooks added 478 distressed firm-years. 

**Approach:**

1. 32 features were constructed from each 10-K filing statement: size (log assets, log public float), leverage, liquidity, profitability, cash flow, interest coverage, growth, loss flags, a distress event in the prior 12 months, and industry group.  
2. The model was trained on 10-Ks filed from years 2012 to 2021, tuned on year 2022, and tested on years 2023 to November 2025\. Four models were employed in the testing phase: Altman Z” was used as a benchmark to be compared against logistic regression, random forest, and gradient boosting. The settings were chosen by each model’s average precision on the validation year (tuning stage).  
3. The decision threshold for the validation year was set to detect at least 80% of distressed firm-years because of the costliness of missing a distressed firm.  
4. During the test stage, each models’ scores were tabulated in ROC-AUC, average precision, recall, precision, and the percentage of cases flagged.  
5. The look-back test measures how the selected random forest model scored defense companies in the testing stage years. In the final application stage, the model was refitted on years 2012 to November 2025 and is applied to the companies’ most recent 10-K filing to compare defense companies’ riskiness to the other companies. The scores each defense company receives helps to construct a ranking, where companies falling above the 73rd risk percentile are put on a “watch list” for close monitoring. The 73rd percentile came from the riskiest 27% of all companies, which was the share needed to reach the 80% recall in the validation year. 

**Final Results:**

| Model | ROC-AUC (95% CI) | Avg. precision (95% CI) | Recall\* | Precision\* | Flagged\* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| Altman Z'' | 0.753 (0.742–0.764) | 0.257 (0.244–0.270) | 0.911 | 0.207 | 62.1% |
| Logistic regression | 0.851 (0.842–0.861) | 0.511 (0.485–0.537) | 0.882 | 0.283 | 44.1% |
| Random forest | 0.909 (0.903–0.916) | 0.604 (0.578–0.629) | 0.921 | 0.383 | 33.9% |
| Gradient boosting | 0.908 (0.901–0.915) | 0.589 (0.564–0.614) | 0.909 | 0.374 | 34.4% |

Test dataset of 2023 to Nov 2025 (12,399 firm-years, 14.1% distressed)  
\*At the threshold fixed on 2022 to reach 80% recall

![][image1]

**Instructions for reproducibility:** 

\*\*\*Requires Python 3.13 and about 1 GB of free disk space. No API keys are needed.

1. Clone repository and enter it:

git clone https\://github.com/ek-create-project/fin410-defense-contractor.git

cd fin410-defense-contractor

2. Create a virtual environment and install pinned packages:

python3.13 \-m venv .venv

source .venv/bin/activate          \# Windows: .venv\\Scripts\\activate

pip install \-r requirements.txt

3. Run everything, takes about 5 minutes:

python run\_all.py

This executes notebooks/02\_analysis.ipynb on the frozen data and rewrites results/ (figures, tables, model). The numbers should match the table above and the committed results/tables/test\_metrics.csv. Alternatively, open notebooks/02\_analysis.ipynb in Jupyter and choose Kernel → Restart & Run All.

4. Quick check (about 1 minute; smaller tuning grids, fewer trees and bootstrap samples):  
   python run\_all.py \--quick  
   (Results go to results/quick/ and should match the committed files there)

From Claude Code: “Re-downloading the data (optional, 60–90 minutes). python run\_all.py \--download re-runs notebooks/01\_data\_collection.ipynb first. The SEC asks every client to identify itself, so set an environment variable with your name and email before running (it is read from the environment and never stored in the repository): export SEC\_USER\_AGENT="Your Name your.email@example.com". Because the SEC and Yahoo keep revising their data, a re-download can change the numbers; the committed frozen data is what the reported results use.

All random seeds are fixed (SEED \= 42, bootstrap and sampling seeds included) and all paths are relative to the repository.”

Repository Layout

| run\_all.py | single entry point (see Reproduce) |
| :---- | :---- |
| notebooks/ | 01\_data\_collection.ipynb (downloads; optional to re-run), 02\_analysis.ipynb (all results) |
| data/ | processed/ (frozen, committed)   raw/ (download cache, not committed) |
| results/ | figures/, tables/, models/ from the full run;  quick/ from the quick run |
| ai\_log/ | prompts given to the AI coding agent, what it produced, what was kept and fixed |
| report/ | written report |
| slides/ | final presentation |
