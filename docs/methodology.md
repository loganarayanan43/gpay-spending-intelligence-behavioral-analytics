# Analytical methodology

## Behaviour review
Aggregate **accepted Sent** transactions monthly and by payment group/category. Reconcile totals to canonical payment counts and amounts. Compare each month with the preceding month and a clearly documented historical baseline. Separate single-event spikes from repeated increases; do not automatically label all unusual transactions as fraud.

## Forecasts
Methods used in the project design:
- `LAST_MONTH`: previous month's observed outflow.
- `AVERAGE_3`: mean of preceding three months.
- `SES_030`: simple exponential smoothing, alpha = 0.30.

Backtest using only observations available before each target month, avoiding look-ahead leakage. Compare absolute errors/MAE and select a method. Prediction intervals are experimental and **not** guaranteed calibrated.

## Holdout discipline
The August 2026 forecast must be recorded from the through-July history *before* reading August actuals. Evaluate only when August coverage is complete, and never overwrite the original prediction/range. Synthetic model ranking and forecasts differ from real-data results.

## Quality controls
Required fields, positive amount, permitted direction, strict UPI transaction ID, source traceability, conflict separation, reconciliation, and idempotent/replay-safe save operations where implemented. Do not claim the synthetic demo has implemented every production control.
