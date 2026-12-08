# AI-agent log — Session 2: data collection notebook

**Agent:** Claude Code (cloud session)
**Dates:** 2026-12-03 to 2026-12-04

## Prompts given to Claude Code (in order)

1. "I have connected my GitHub, let's begin the data collection notebook."

## What Claude produced

- `notebooks/01_data_collection.ipynb`: builds the company universe from SEC XBRL frames (15,180 companies),
  downloads filing histories and 10-K financial values, labels distress from 8-K items, and pulls Yahoo Finance
  market data for a secondary analysis.
- A test run on the first 60 companies before the full run (about 1.5 hours of downloads in total).

## Problems Claude found and fixed during testing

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

## Later fix: errors found by my hand check (done in Session 4)

I hand-checked the 40-event sample (`results/tables/label_validation_sample.csv`): 34 of 40 correct (85%). The
agent traced the 6 errors to rule problems and changed this notebook. The fix is recorded here because it changes
this notebook's rules; the session itself is logged in `04_reproducibility_and_drafts_session.md`.

| Problem found | Example from my check | Fix |
|---|---|---|
| Every delisting notice within 90 days of a merger 8-K was excluded without reading it (5,332 notices) | Centric Brands (price), Sport Chalet (equity) | Read all notices; in a merger window exclude only when the text says the delisting is caused by the merger |
| Exchange rule numbers and some wording not recognized | General Moly (NYSE American 1003(f)(v) "low price"), RCI Hospitality (Nasdaq 5250(c)(1) "have not yet filed") | Added Nasdaq/NYSE rule numbers and late-filing wording |
| Amended 8-K/A with no reason in its text | Core Scientific | An amendment takes the classification of the original notice it amends (within 60 days) |
| Item 1.03 used for non-bankruptcy news | Petro USA (reverse split) | A 1.03 counts only if the text mentions bankruptcy, receivership, insolvency, etc. |
| Text reader picked a cross-reference instead of the real section | "Item 1.03 ... is incorporated herein by reference" | Use the mention followed directly by the item title; 776 filings re-downloaded |
| Two new phrases matched too much (found by the agent reading samples after the first rerun) | "financial condition" in boilerplate; NYSE 802.01B also covers the 300-shareholder minimum | Narrowed to "financial condition ... impaired"; dropped 802.01B, added "average market capitalization" |

Result: 4,260 -> 4,738 distressed firm-years (597 bankruptcies, 4,494 financial delisting notices); 487
firm-years became distressed and 9 stopped being distressed. All 40 sample events now match my verdicts. 34
"bankruptcies" were dropped; the agent showed samples (e.g. AT&T reporting a credit-line change under Item 1.03),
and they were mis-tagged 8-Ks.

## What I kept / what I changed

- Session 2 was mostly Claude Code running the data and constructing the notebook so I couldn’t be as hands on as in Session 1. But there were still things I had to make a call on.
  - After finalizing with Professor Yu, I confirmed with Claude Code I was going to drop the 10-K text because of the constraints on computational capability and budget costs. I also chose to “freeze the data.” Since exact reproducibility of the exercise is a key grading component, allowing the data to update when the Professor/someone else reruns the code would cause the numbers to drift to the present, causing them to get different numbers from me. Thus, I froze the data up until 30 Nov 2026.
- There were also times I questioned Claude on what it did and/or checked it work:
  - After Claude finished constructing the data analysis notebook, I prompted Claude to explain what it had just done and why. This was so I could orient myself to where we were in the process. 
  - I manually reviewed 40 label events, where Claude assigned what kind of distress event a company was going through (ex: financial delisting, bankruptcy). This entailed me reading 8-K text to see for myself whether Claude’s classifications of those randomly selected companies were right. I assessed that 6 out of the 40 were incorrect, such as a company being listed for bankruptcy not actually citing bankruptcy anywhere in their 8-K. It is important to note that Claude had previously said that there were “0 mismatches,” which goes to show that AIs can be wrong when they make such claims. As a result, this meant we had to amend the way labels were assigned and notebooks were rerun.
