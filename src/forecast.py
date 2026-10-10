"""Three explainable synthetic monthly forecasting baselines. No future leakage."""
import argparse
import csv
from decimal import Decimal
from collections import defaultdict

ALPHA = Decimal("0.30")
METHODS = ("LAST_MONTH", "AVERAGE_3", "SES_030")

def predict(method, history):
    h = [Decimal(str(x)) for x in history]
    if len(h) < 3:
        raise ValueError("Need at least 3 historical observations")
    if method == "LAST_MONTH":
        return h[-1]
    if method == "AVERAGE_3":
        return sum(h[-3:]) / 3
    if method == "SES_030":
        value = h[0]
        for item in h[1:]:
            value = ALPHA * item + (Decimal(1) - ALPHA) * value
        return value
    raise ValueError(f"Unknown method: {method}")

def backtest(series):
    rows = []
    for i in range(3, len(series)):
        month, actual = series[i]
        history = [value for _, value in series[:i]]
        for method in METHODS:
            estimated = predict(method, history)
            rows.append((month, method, actual, estimated, abs(actual - estimated)))
    return rows

def run(monthly):
    with open(monthly, newline="", encoding="utf-8-sig") as f:
        source = list(csv.DictReader(f))
    # Force the holdout boundary, even if the supplied monthly reference includes August actuals.
    source = [r for r in source if r["month"] < "2026-08-01"]
    series = [(r["month"], Decimal(r["accepted_outflow_inr"])) for r in sorted(source, key=lambda x: x["month"])]
    if len(series) < 6:
        raise ValueError("Insufficient historical months")
    backtests = backtest(series)
    mae = {}
    for method in METHODS:
        errors = [r[4] for r in backtests if r[1] == method]
        mae[method] = sum(errors) / len(errors)
    winner = min(METHODS, key=lambda method: mae[method])
    candidate = predict(winner, [value for _, value in series])
    print("Historical months:", len(series), "Backtests:", len(backtests))
    for method in METHODS:
        print(method, "MAE:", round(mae[method], 2))
    print("Holdout: 2026-08-01 | Method:", winner, "| Prediction INR:", round(candidate, 2))
    print("Holdout status: AWAITING_ACTUALS (August data not read into training)")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--monthly", default="data/synthetic/monthly_expected.csv")
    a = p.parse_args()
    run(a.monthly)
