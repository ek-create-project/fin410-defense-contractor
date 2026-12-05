# Predicting Defense Contractor Financial Distress

FIN 410 – Data Mining & Machine Learning, Project 2
**Team:** Edward Kim (individual project)

> Work in progress — sections marked *TBD* are filled in as the project is completed.

## Problem
Contracting officers must judge whether a contractor can financially perform. Large defense
contractors almost never fail, so there are too few examples to learn from. This project trains a
financial-distress model on the broad universe of U.S. public companies and then applies it to
defense and aerospace contractors.

**Question:** can public financial-statement data (SEC EDGAR XBRL) and market data (Yahoo Finance)
predict whether a company will experience a distress event within 12 months of filing its 10-K?

**Distress label:** a firm-year is *distressed* if, within 12 months after its 10-K filing date, the
company files an 8-K reporting **Item 1.03 (bankruptcy)** or **Item 3.01 (delisting notice)** that is
not tied to a merger or change of control.

## Data
| Source | Content | Access |
|---|---|---|
| SEC EDGAR submissions API | Company profile (SIC industry, filer category), filing history, 8-K item codes | Public, no key |
| SEC EDGAR XBRL company-facts API | Annual financial-statement values from each 10-K | Public, no key |
| Yahoo Finance via `yfinance` | Daily prices/volume (secondary features only) | Public, unofficial API |

Data are frozen as of **2026-11-30**. Processed data are committed in `data/processed/`, so the
analysis runs without any downloads. SEC EDGAR data are U.S. government works in the public domain; Yahoo Finance
prices are not redistributed (only derived 12-month statistics and monthly closes of defense/aerospace stocks).

| Frozen data set | Size |
|---|---|
| Companies in the SEC universe (reported total assets 2011–2025) | 15,180 |
| Firm-years (10-Ks filed 2012-01-01 to 2026-11-30, excluding financials, utilities and SPACs) | 64,739 from 9,530 companies |
| Firm-years with a known 12-month outcome (10-K filed by 2025-11-30) | 60,929 |
| Distressed firm-years | 4,260 (7.0%): 610 bankruptcy, 3,956 financial delisting notice |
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
merger and describes a *financial* compliance failure (share price below $1, equity shortfall, late 10-K/10-Q,
bankruptcy, suspension by the exchange); voluntary exchange transfers, deregistrations, governance notices,
warrant-only delistings and the 2021 wave of late filings caused by SPAC warrant-accounting restatements are
excluded. This uses the text of the 8-K item section only to build the label; no filing text is a model input.
A random sample of counted and excluded events is in `results/tables/label_validation_sample.csv` for review.

**SPACs are excluded.** Special purpose acquisition companies (shells that hold IPO money in trust until they
merge with a private company) normally carry SEC code 6770 and are excluded with the financial companies. 97
SPACs filed under an operating industry code (e.g. FACT II Acquisition Corp. under "aircraft parts") are also
removed: name contains "Acquisition Corp/Co/Inc", "Merger Corp" or "Blank Check" and no revenue in any 10-K.
Their delisting notices reflect missed merger deadlines, not failing businesses (33% "distress" rate vs 7%).

## Repository layout
```
notebooks/   01_data_collection.ipynb (downloads; optional to re-run), 02_analysis.ipynb (all results)
data/        processed/ (frozen, committed)  raw/ (download cache, not committed)
results/     figures/ and tables/ produced by the notebooks
ai_log/      prompts given to the AI coding agent and notes on what was kept/fixed
report/      written report (TBD)
slides/      final presentation (TBD)
```

## Reproduce
*TBD*

## Results
*TBD*
