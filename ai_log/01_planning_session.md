# AI-agent log — Session 1: planning and data feasibility

**Agent:** Claude Code (cloud session)
**Date:** 2026-12-03

## Prompts I gave the agent (in order)

1. Uploaded my approved proposal slides and the Project 2 assignment directions. Asked the agent to digest the
   directions and list the deliverables, without building anything yet. Noted the deadline is 08 Dec 23:59.
2. Told the agent I prefer Jupyter notebooks, I am starting from scratch, the distress horizon is 12 months,
   the data must be frozen, and I am considering dropping the 10-K risk-factor text. Asked what else it needed.
3. Gave the GitHub repo, the SEC contact email, and decided to collect only yfinance + SEC XBRL for now
   (10-K text pending my professor's OK). Asked how bankruptcy can be detected without the 10-K text, and
   which model type fits (neural network vs. logistic regression / trees / random forest).
4. "Show me what data we're pulling from yfinance and the SEC EDGAR."
5. Asked why the project is split into several notebooks instead of one.
6. Said I was having second thoughts about whether the target is feasible; asked if another target is better.
7. Asked whether the feasibility check would be part of the model (no — scratch only).
8. Asked what happens if there are too few events and where the sample of companies comes from.
9. Asked whether the check could use 750 companies instead of 1,000.
10. Connected GitHub and asked the agent to begin the data-collection notebook.

## What the agent produced

- A summary of the deliverables, grading weights and risks (repeatability, survivorship bias, SEC User-Agent,
  no free Russell 3000 list, label definition, commit history).
- The labeling idea: use **8-K item codes** from the SEC filing index (Item 1.03 bankruptcy, Item 3.01
  delisting notice) within 12 months after each 10-K — no document text needed.
- Model plan: Altman Z benchmark → logistic regression baseline → random forest / gradient boosting,
  with a time-based train/test split and a recall-oriented threshold.
- Live API samples (Lockheed Martin) showing the fields available from SEC submissions and XBRL facts.
- A yfinance test showing **survivorship bias**: SIVB returns no data, and BBBY now belongs to a different
  company. Decision: SEC-only data for the main model; yfinance for secondary analysis only.
- A one-off feasibility check (scratch, not in this repo) on 1,000 random companies + 80 defense/aerospace
  companies: ~0.9% of firm-years have a bankruptcy 8-K within 12 months (39 events in the sample,
  ~550 estimated in the full universe), so the target is feasible.
- Found that many Item 3.01 notices are caused by **mergers or exchange transfers** (e.g. Honeywell, Garmin,
  Rockwell Collins). Decision: count a 3.01 only when it is not tied to a merger / change of control.

## What I kept / what I changed

*(Edward to complete: which suggestions I accepted, which I changed, and why.)*
