# AI-agent log — Session 2: data collection notebook

**Agent:** Claude Code (cloud session)
**Dates:** 2026-12-03 to 2026-12-04

## Prompts I gave the agent

1. "I have connected my GitHub, let's begin the data collection notebook."

## What the agent produced

- `notebooks/01_data_collection.ipynb`: builds the company universe from SEC XBRL frames (15,180 companies),
  downloads filing histories and 10-K financial values, labels distress from 8-K items, and pulls Yahoo Finance
  market data for a secondary analysis.
- A test run on the first 60 companies before the full run (about 1.5 hours of downloads in total).

## Problems the agent found and fixed during testing

| Problem found | Example | Fix |
|---|---|---|
| Delisting notices (Item 3.01) caused by mergers | Honeywell, Rockwell Collins | Exclude a 3.01 when a 2.01/5.01 8-K is within 90 days |
| Voluntary exchange transfers counted as distress | AMD, Cheniere, Apache | Read the Item 3.01 section; count only financial failures |
| The item's own title ("failure to satisfy... transfer of listing") matched the search words | almost every notice | Remove the title text before searching |
| Title variants made real failures look voluntary | Gossamer Bio, Minerva Surgical | Looser title pattern; moving down to Nasdaq Capital Market = distress |
| "Voluntary" elsewhere in the text hid real failures | Marin Software (late 10-K) | Unambiguous phrases (bid price, late filing) always count |
| "Suspend" also used for a company's duty to file reports | Andrea Electronics deregistration | Only a suspension by the exchange counts |
| Subsidiary-only bankruptcies | Adams Resources (2017) | Count a 1.03 only if the company itself is a debtor |
| Recreational boat makers flagged as defense | Malibu Boats, MasterCraft | Removed SIC 3730 from the defense flag |
| Container restart stopped the full run | — | Downloads are cached on disk, so the run resumed |

Each rule change was checked against the 30 hand-read notices from the test run (0 mismatches) and against
random samples of newly counted/excluded events.

## What I kept / what I changed

*(Edward to complete. Suggested: review `results/tables/label_validation_sample.csv`, mark each row
correct/wrong in the `my_verdict` column, and summarise the label accuracy here.)*
