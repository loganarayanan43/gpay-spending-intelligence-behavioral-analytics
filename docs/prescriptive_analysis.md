# Prescriptive analysis — from patterns to practical decisions

> **Portfolio demonstration using synthetic data only.** All figures below are calculated from the fictional May 2025–July 2026 datasets in this repository. They do not represent the project owner's genuine financial position. These are **analyst recommendations**, not actions already implemented or measured in the live n8n workflow.

## Executive assessment

The main takeaway from this dataset is that **cash outflow and day-to-day spending are not interchangeable**. Across 15 months, 1,007 accepted outgoing payments total **₹8,86,129.29**. Of that, **₹3,55,153.90 (40.1%)** is grouped as friends-and-family transfers, **₹4,35,209.11 (49.1%)** as likely spending, and **₹95,766.28 (10.8%)** as other or unresolved payments.

My first recommendation would **not** be to reduce the largest outflow category. Transfers could represent rent sharing, reimbursements, loans or support to family; the available records do not tell us which. Cutting them just because they are large would produce an attractive-looking chart but potentially poor advice. I would first establish **what each payment actually represents**, then apply controls only where there is a genuine decision to make.

## 1. Treat transfers separately when planning a budget

**What I see:** Friends-and-family transfers account for about **40% of recorded outflow**. This is too material to combine casually with consumer expenses.

**What I would recommend:** Maintain two views side by side: **total cash leaving the account** for liquidity planning and **verified personal spending** for discretionary-budget decisions. Ask whether the biggest transfers were repayments, shared expenses, support, or purchases made on someone else's behalf. If their purpose is unknown, retain an **unresolved** label rather than guessing.

**Decision benefit:** Less risk of interpreting high transfer volume as overspending.

**How to check progress:** Percentage of transfer value whose purpose has been verified. This is a *proposed* quality KPI; the dataset does not already contain verified purposes.

## 2. Investigate shopping spikes before changing behaviour

**What I see:** In **October 2025**, the synthetic data records **₹54,911.12** in Shopping & Retail across **5 payments**, versus **₹15,455.47** across **8 payments** in September. October's retail amount is about **56% of that month's total outflow**. Another smaller month-to-month jump appears in July 2026: **₹13,219.84** in retail compared with **₹2,648.94** in June.

**What I would recommend:** Review the *reason* for the largest retail purchases first. Were they planned, one-time replacements, or repeatable impulse purchases? For discretionary purchases, a **24–48-hour decision window** and a simple monthly retail allowance could be tested. I would **not** assume the October event repeats every month or claim these purchases were wasteful.

**How to check progress:** Track discretionary retail spending, number of unplanned purchases, and whether the next two or three months return to baseline. Compare against prior months without treating a single spike as a sustained shift.

## 3. Run a small trial on food spending rather than impose a blanket cut

**What I see:** Food & Dining rose from **₹4,350.33 in May 2026** to **₹6,904.32 in June** and **₹8,225.61 in July**. That is roughly an **89% increase from May to July**; payment counts rose from **11 to 15** over the same period. This is worth checking, although three months are not enough to prove a long-term trend.

**What I would recommend:** Review whether the rise came from more frequent orders, higher average order values, or one-off social occasions. If these are genuinely optional purchases, **test** a weekly allowance or reduce repeat convenience orders before affecting essentials. A *hypothetical* 10% reduction from July's category amount would equal approximately **₹823 in a month** if the same starting level were otherwise repeated. This is a scenario, **not** an achieved or guaranteed saving.

**How to check progress:** Compare weekly food outflow, payment frequency, and average amount for four weeks while checking that the change is sustainable.

## 4. Improve the labels before automating financial advice

**What I see:** **₹95,766.28** — about **10.8% of all synthetic outflow** — remains in an unresolved group. That is a meaningful blind spot in any analysis claiming to explain spending behaviour.

**What I would recommend:** Prioritize reviewing **high-value ambiguous payments**, rather than relabeling everything automatically from the counterparty's name. A transaction should become “verified spending,” “transfer,” or “reimbursement” only when the evidence supports it. Continue reporting unresolved amounts explicitly.

**How to check progress:** Monitor the share of outflow with a reviewed payment purpose and ensure the sum of all payment groups still reconciles to the accepted cash-outflow total.

## 5. Use the forecast to prepare, not to declare a financial risk

**What I see:** The separate **synthetic August 2026 holdout candidate** is **₹52,233.35**, selected using **AVERAGE_3**, with an experimental range of **₹24,941.46–₹79,525.24**. This differs from the original private-data forecast and must not be presented as an actual personal prediction.

**What I would recommend:** Use a forecast as an early planning signal. If a user supplies a budget, compare the forecast with that budget and investigate the gap. Otherwise, report the model's expected outflow and uncertainty **without** labeling the person “high risk.” Preserve the forecast issued before August actuals are loaded, then evaluate its error on the held-out month. Do not revise history to make the forecast look better.

**How to check progress:** Compare absolute forecast error and interval coverage after actuals become eligible. The interval is experimental and does not guarantee 80% coverage.

## Priority and ownership

| Priority | Proposed action | Reason | How I would measure success |
|---|---|---|---|
| **1 — First** | Separate verified spending from personal transfers | Transfers account for 40.1% of outflow | Verified-purpose coverage and accurate cashflow reconciliation |
| **2 — First** | Review high-value unresolved payments | 10.8% remains ambiguous | Lower unresolved-value share, with documented evidence |
| **3 — Next** | Investigate retail spikes | October 2025 is concentrated in 5 retail payments | Fewer *unplanned* repeat spikes, without suppressing planned purchases |
| **4 — Trial** | Test a modest food-spending guardrail | May–July increases deserve explanation | Four-week change in frequency and optional outflow |
| **5 — Ongoing** | Track forecast versus an optional user budget | Forecasts help plan, not diagnose distress | Backtest error, holdout evaluation and meaningful budget variance |

## The decision I would put in front of a stakeholder

> “I would start by improving the distinction between transfers and genuine spending before setting a savings target. The available synthetic data then points to two areas worth reviewing: unusually large retail months and a recent increase in food orders. I would test small, measurable changes instead of making a broad spending cut, and I would use the forecast to support planning rather than to claim that someone is financially at risk.”

## What this analysis does *not* claim

- This is **prescriptive reasoning on fictional transactions**, not proof of action effectiveness or a deployed automated recommendation engine.
- A named payee or category label does **not** establish a verified payment purpose.
- Unusual spending does not establish fraud, poor decisions, or a permanent behavioural shift.
- No salary, income, bank balance, repayment obligation, or user-approved budget is present here; **affordability and financial distress cannot be inferred**.
- The proposed controls and example savings are **unvalidated experiments**, not measured results.

**Evidence:** [monthly synthetic summaries](../data/synthetic/monthly_expected.csv), [monthly synthetic categories](../data/synthetic/category_monthly.csv), and [synthetic forecast candidate](../data/synthetic/august_holdout_prediction.csv).
