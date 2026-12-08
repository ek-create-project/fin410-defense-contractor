# AI-agent log — Session 1: planning and data feasibility

**Agent:** Claude Code (cloud session)
**Date:** 2026-12-03

## Prompts given to Claude Code (in order)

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
- This section was where I provided Claude Code with my intent. I had to be detailed with the information I provided to minimize confusion – with AI agents, failing to provide detailed instructions leaves a lot of room for the AI to interpret by themselves and create a product not aligned with your intent, forcing you to do double-work to fix the mistakes. 
- The biggest change I made was the decision to remove the 10-K texts:
   - While I had briefly previewed 10-K filings during the proposal phase, I realized that, at the scale of information I would be looking at (I needed to get data on hundreds, potentially thousands of companies), reading through text-heavy documents would be beyond my scope. It would be prohibitively costly in terms of what my subscription to Claude could process. I was confident that I could still gather enough numerical data for the model, even without the text. I decided to check with Professor Yu about my concerns and received approval to proceed with just looking at the SEC EDGAR database and Yahoo Finance.
- I began a trend that would continue throughout my engagement with Claude Code, critical engagement:
   - I asked what I needed from the AI agent “What do you need from me?” for several reasons: 1), to say outright the deliverables I needed to get done; 2), to prompt Claude to reach out to me with questions so that I could be the one making decisions, rather than the AI making possibly flawed assumptions that would create double work later on. 
While Claude is the most competent AI model I have worked with, I could not take its product at face value and say “yes, go on” after each return. I would read through the returns and challenge/question why the AI did certain things or when I was confused and needed clarification. 
- Some topics I questioned Claude on or had to make a decision:
   - Having just finished project 1, where I made a neural network to analyze German credit users, I prompted Claude if neural networks were worth exploring. However, I decided to keep the predetermined models: Altman Z benchmark, logistic regression, random forest, and gradient boosting. 
   - Another important item I made the call on was realizing thatYahoo Finance would be missing companies that had gone under, which would defeat the whole point of training/testing the model on companies to predict if a defense contractor would experience distress. When Claude brought that up and gave me a choice, I decided to use the SEC EDGAR database as the main training/test and use Yahoo Finance data as secondary information. 

