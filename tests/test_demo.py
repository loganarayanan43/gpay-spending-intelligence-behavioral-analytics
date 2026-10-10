"""Privacy-safe pipeline checks against synthetic CSV references."""
import csv
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

class SyntheticDemoTests(unittest.TestCase):
    def test_historical_counts(self):
        rows = read("data/synthetic/transactions_history.csv")
        self.assertEqual(len(rows), 1345)
        self.assertEqual(sum(r["transaction_type"] == "Sent" for r in rows), 1007)
        self.assertEqual(sum(r["transaction_type"] == "Received" for r in rows), 338)

    def test_only_synthetic_ids(self):
        rows = read("data/synthetic/transactions_history.csv")
        self.assertTrue(all(r["is_synthetic"] == "TRUE" for r in rows))
        self.assertTrue(all(r["upi_transaction_id"].startswith("990000") for r in rows))
        self.assertEqual(len({r["upi_transaction_id"] for r in rows}), len(rows))

    def test_holdout_is_separate(self):
        history = read("data/synthetic/transactions_history.csv")
        holdout = read("data/holdout/transactions_august.csv")
        self.assertEqual(len(holdout), 111)
        self.assertTrue(all(r["transaction_date"] < "2026-08-01" for r in history))
        self.assertTrue(all(r["transaction_date"] >= "2026-08-01" for r in holdout))

    def test_monthly_reconciliation(self):
        history = read("data/synthetic/transactions_history.csv")
        monthly = read("data/synthetic/monthly_expected.csv")
        total = sum((Decimal(r["outflow_amount_inr"]) for r in history), Decimal(0))
        expected = sum((Decimal(r["accepted_outflow_inr"]) for r in monthly if r["month"] < "2026-08-01"), Decimal(0))
        self.assertEqual(total, expected)

    def test_backtest_count_and_holdout_blindness(self):
        rows = read("data/synthetic/forecast_backtests_36.csv")
        self.assertEqual(len(rows), 36)
        holdout = read("data/synthetic/august_holdout_prediction.csv")
        self.assertEqual(len(holdout), 1)
        self.assertEqual(holdout[0]["actual_inr"], "")
        self.assertEqual(holdout[0]["evaluation_status"], "AWAITING_ACTUALS")

if __name__ == "__main__":
    unittest.main()
