# Three-page Power BI dashboard — synthetic source and screenshots

The original local dashboard uses private cashflow data. For this portfolio, we recreated its layouts using **fictional financial figures** from the synthetic datasets under `data/synthetic/`. The PNG previews are **rendered reproductions, not photographs of Power BI Desktop nor proof of successful app execution**.

## 01 Cashflow overview
![Cashflow overview — synthetic](../assets/screenshots/01_cashflow_overview_synthetic.png)

Business question: **Where is money flowing out?** Track accepted Sent outflow, payment count, average payment, historical monthly totals, rolling 3-month median, categories and payment groups. Cash transfers must not automatically be described as discretionary spending.

## 02 Behaviour & drivers
![Behaviour and drivers — synthetic](../assets/screenshots/02_behaviour_drivers_synthetic.png)

Business question: **Why did the pattern change?** Review deviations against previous three complete months, month-over-month category differences and selected drivers. Use review flags as prompts for human investigation, not fraud allegations or proof of structural change.

## 03 Forecast & risk
![Forecast and risk — synthetic](../assets/screenshots/03_forecast_risk_synthetic.png)

Business question: **What may happen and how trustworthy is the estimate?** Compare LAST_MONTH, AVERAGE_3 and SES_030 across common historical backtest periods. Keep an August 2026 holdout separate from history used to build the forecast. The forecast interval is experimental.

## Editable Power BI source package

[**Download: GPay_Dashboard_3Page_Synthetic_Project.zip**](../powerbi/GPay_Dashboard_3Page_Synthetic_Project.zip)

The archive is based on the newly supplied complete `.pbip` export: **3 real page definitions, 69 editable visual JSON definitions, existing DAX measures and relationships**. We replaced the five PostgreSQL-based imported tables with in-memory Power Query M `#table` sources generated from fictional synthetic monthly, category, forecast, model-performance, and counterparty data. This removes live database dependencies while retaining the report's conceptual structure.

**Verification status:** ZIP members, JSON, structure and absence of original PostgreSQL connection strings and identifiable counterparty names have been checked. **Power BI Desktop opening, DAX refresh and full three-page visual fidelity have not been tested** here. Treat this as an editable portable demo with validation pending, not a verified production-ready PBIP.

The older, separately uploaded `powerbi/GPay_Dashboard.Report/` metadata directory is an incomplete earlier reference. Use the ZIP linked above for the three-page project.

The original private screenshots are intentionally excluded because they expose personal payees and real amounts.
