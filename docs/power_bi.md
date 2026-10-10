# Power BI — three-page dashboard story

**Privacy:** The original Power BI screenshots contain real financial totals and identifiable counterparties. Those originals, their numerical values, and their cached personal data are deliberately not published. The three linked SVG images are newly authored **schematic diagrams**, not screenshots or exact reproductions.

## 01 Cashflow overview
![Cashflow overview schematic](../assets/dashboard_previews/01_cashflow_overview_SYNTHETIC.svg)

Purpose: how much money flowed out? Shows accepted Sent cash-outflow, transaction count, average payment, monthly trend versus the previous 3-month median, payment-group composition, category distribution, and monthly detail with coverage. Friend and family transfers are cash outflow, not necessarily consumption.

## 02 Behaviour & drivers
![Behaviour & drivers schematic](../assets/dashboard_previews/02_behaviour_drivers_SYNTHETIC.svg)

Purpose: why did a month change? Uses comparison to a prior-three-complete-month rolling median, a configurable review threshold, month-over-month category movement, and review-oriented driver tables. An unusual month is a signal to investigate, not a finding of fraud or permanent behavioural change.

## 03 Forecast & risk
![Forecast & risk schematic](../assets/dashboard_previews/03_forecast_risk_SYNTHETIC.svg)

Purpose: how reliable are forecasts? Evaluates LAST_MONTH, AVERAGE_3, and SES_030 on comparable historical periods; displays forecast MAE and a separate August 2026 holdout. A forecast must be saved before using the holdout's actual observations. Experimental interval bounds are not guaranteed coverage.

## Technical status
The checked-in `.pbip` and Report metadata do **not** contain all three pages' original editable visual definitions. A source SemanticModel archive exists in the conversation, but its PostgreSQL connections point to a live local database, and its cache and local-settings files are excluded for privacy. **A complete synthetic-only working Power BI project is still pending.**

All transaction CSVs provided in this repository are synthetic. The visuals documented here describe the real dashboard's analytical *design*; the preview images do not reproduce its real financial figures.
