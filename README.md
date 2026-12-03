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
analysis runs without any downloads. *Sizes: TBD*

## Repository layout
```
notebooks/   01_data_collection.ipynb (downloads; optional to re-run), 02_analysis.ipynb (TBD)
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
