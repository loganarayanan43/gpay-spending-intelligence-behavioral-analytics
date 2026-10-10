# GPay Spending Intelligence & Behavioral Analytics

> **Privacy-first portfolio demonstration — 100% synthetic transactions.** The original GPay transaction data is intentionally not published because it contains sensitive personal financial information, counterparties, and transaction identifiers. No real personal statements, real UPI IDs, or original monetary totals are included. This GitHub repository is currently **private**.

End-to-end spending intelligence portfolio covering **ETL-style transaction ingestion**, **data quality**, **behavioral analysis**, **rolling forecast evaluation**, and **Power BI reporting**. The live project uses **n8n + JavaScript + PostgreSQL + Power BI**. This repository contains a **privacy-safe synthetic demonstration, Python/SQL validation utilities, and separately sanitized n8n workflow references**. The actual private transaction data and unmodified live exports are not published.

## What problem does it solve?

Raw statement files have inconsistent layouts, duplicate occurrences, disputed duplicates, and ambiguous transaction purposes. The architecture separates trustworthy canonical payments (Workflow A) from downstream monthly and forecasting analysis (Workflow B).

## Architecture

```mermaid
flowchart LR
 S["Synthetic XLSX statement examples"] --> A["Workflow A: parse / validate / classify / deduplicate"]
 A --> Q{Data quality gate}
 Q -->|Accepted| DB[(PostgreSQL trusted transactions)]
 Q -->|Rejected or conflict| QA[(Quality review)]
 DB --> B["Workflow B: monthly behavior / changes / forecasts"]
 B --> M[(PostgreSQL analytics tables)]
 M --> P["Power BI: 3 advanced report pages"]
```

- **Workflow A (ETL):** parse statements, standardize dates, validate mandatory fields, classify with deterministic rules, deduplicate by UPI transaction ID, isolate conflicts and rejected records, reconcile outcomes, save canonical transactions.
- **Workflow B (analytics ETL):** check A readiness, read trusted `ACCEPTED` `Sent` payments, compute monthly/category metrics, compare baselines, detect changes, backtest three simple methods, issue an August holdout, later evaluate against unseen actuals.
- **Power BI:** (1) Cashflow overview, (2) Behaviour & drivers, (3) Forecast & risk. A three-page editable-source bundle is available with embedded synthetic sample data; Power BI Desktop opening has not been independently tested. Only modeled outputs should feed the final report.

Read [architecture](docs/architecture.md), [dataset dictionary](docs/data_dictionary.md), [analytics methodology](docs/methodology.md), and [Power BI plan](docs/power_bi.md).

## Synthetic demo summary

| Segment | Transaction rows | Outgoing | Incoming | Coverage |
|---|---:|---:|---:|---|
| Historical sample | 1,345 | 1,007 | 338 | May 2025–July 2026 |
| August holdout (separate) | 111 | 85 | 26 | August 2026 |

Fake UPI IDs are 12 digits and all sources carry `SYNTH_` identifiers. Dataset includes intentional repeat occurrences, conflict examples, invalid rows, a one-time purchase spike, a sustained food-purchase uplift, and recurring payment patterns.

**Important:** the synthetic dataset matches the *historical row-count profile*, but **not** the original real-world monetary totals, merchant distribution, category rules, or model winner. Synthetic demo forecast results do not represent real predictions.

## Get started (safe, no n8n installation needed)

```bash
python -m unittest discover -s tests -v
python -m src.validate --history data/synthetic/transactions_history.csv --august data/holdout/transactions_august.csv
python -m src.forecast --monthly data/synthetic/monthly_expected.csv
python -m src.build_marts --history data/synthetic/transactions_history.csv --output-dir output
```

Python >=3.10, standard library only. The last command builds monthly and category aggregation files. The `output/` directory is Git-ignored.

You can also import the sample CSVs to an **isolated** PostgreSQL schema using [`sql/001_synthetic_demo.sql`](sql/001_synthetic_demo.sql) and CSV import instructions in [`docs/local_setup.md`](docs/local_setup.md).

## Demonstration data locations

- `data/synthetic/transactions_history.csv`: synthetic accepted transactions through July 2026.
- `data/holdout/transactions_august.csv`: August held separately for holdout evaluation.
- `data/synthetic/monthly_expected.csv`, `category_monthly.csv`: reconciliation references.
- `data/synthetic/forecast_backtests_36.csv`: **synthetic example backtests**; these are not official saved runs from the live Workflow B.
- `data/synthetic/august_holdout_prediction.csv`: separate August forecast trained only on earlier synthetic history; deliberately leaves actual blank.
- `data/quality_cases.csv`: 30 exact repeats, 5 conflicts, 4 rejected examples.
- `data/raw_examples/`: illustrative two-row XLSX examples are provided in the separately downloadable local ZIP. They are deliberately not published until their parser mapping is independently verified.

## Sanitized n8n workflow references

The original project has n8n Workflow A and Workflow B. Their **sanitized, inactive reference exports** are provided under [`workflows/sanitized/`](workflows/sanitized/) after removing credential links, private Drive references, personal name lists, and instance identifiers. The unmodified live exports and genuine transaction data have **not** been published. These references retain architecture and logic but are **not plug-and-play**; they require synthetic test credentials, database functions, and verification. See [`workflows/README.md`](workflows/README.md).

## Power BI dashboard — three pages

The dashboard originally visualized private transactions. **All three previews below are newly rendered images made exclusively from the repository's synthetic datasets**, following the real report's layout. The original screenshots, real amounts and personal payee names are not shared.

### 01 — Cashflow overview

![Power BI Cashflow Overview — synthetic data screenshot](assets/screenshots/01_cashflow_overview_synthetic.png)

Compare cash outflow, payment counts and monthly baseline, with payment-group and category breakdowns.

### 02 — Behaviour & drivers

![Power BI Behaviour & Drivers — synthetic data screenshot](assets/screenshots/02_behaviour_drivers_synthetic.png)

Investigate unusual month-to-month changes and category drivers, without treating a flag as fraud or definitive evidence of overspending.

### 03 — Forecast & risk

![Power BI Forecast & Risk — synthetic data screenshot](assets/screenshots/03_forecast_risk_synthetic.png)

Review saved historical backtests, method comparisons and an isolated August 2026 holdout forecast.

**Editable Power BI project:** [Download the 3-page synthetic PBIP bundle](powerbi/GPay_Dashboard_3Page_Synthetic_Project.zip). It includes **three report pages, 69 visual JSON definitions, and the DAX semantic model**. All five original PostgreSQL import queries were replaced by **embedded, fictional Power Query sample tables**. This is a portable source bundle; **it has not been opened and validated in Power BI Desktop**, so minor model or visual adjustments may be needed.

See [Power BI documentation](docs/power_bi.md) and [Power BI source-package instructions](powerbi/README.md). The ZIP does not contain genuine payment records, live database connections or local credential files.

## Prescriptive analysis — what should happen next?

**The main recommendation isn't to cut the biggest number on the chart. It's to understand what that number actually represents.** In the fictional 15-month dataset, 40.1% of recorded outflow is friends-and-family transfers, which cannot automatically be treated as discretionary spending. Before setting a savings target, I would separate verified consumption from transfers and review payments whose purpose is unresolved.

Two patterns deserve a closer look: a concentrated retail spike in October 2025 and the recent rise in food-and-dining payments from May to July 2026. Instead of assuming either represents waste, I would **investigate the drivers, test modest controls where appropriate, and measure whether behaviour changes**. The August forecast is useful for planning but cannot establish financial distress without a user-defined budget.

**[Read the full, evidence-based prescriptive analysis →](docs/prescriptive_analysis.md)**

*These are analyst recommendations based on 100% synthetic data — not validated savings, real personal financial advice, or actions already deployed in the n8n workflows.*

## Privacy & honesty

- Original real GPay transactions are **intentionally excluded for privacy**. Genuine payment statements, account details, counterparties, credentials, and database backups must never enter this repository, even while it is private.
- Never upload the original local `.git/` history if private transactions were previously committed. Start from this clean new folder.
- Data is fabricated; payment groups are inferred, not verified consumption. Personal transfers are included in **cash outflow**, not claimed to be merchant spending.
- This is a portfolio prototype, **not a production banking platform**. There are no guarantees of bank-grade risk accuracy or statistically calibrated forecast coverage.
- See the mandatory [pre-publication checklist](docs/security_checklist.md).

## Project status disclosure

This starter is runnable as a *synthetic demonstration*. The sanitized n8n JSON files are **reference-only**, not a ready-to-execute copy of the private live environment. A Power BI `.pbip` manifest has been included but its Report and SemanticModel folders are still missing, so a usable dashboard is **not yet published**. The original Workflow B persistence/holdout end-to-end verification and final Power BI report should be documented separately once finished.

## License

MIT license covers this repository's code and documentation; sample financial records are fictional.