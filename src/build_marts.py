"""Build tiny synthetic monthly cashflow and category marts from canonical CSV."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

def run(history, output_dir):
    month_counts = defaultdict(int)
    month_amounts = defaultdict(lambda: Decimal("0"))
    cat_counts = defaultdict(int)
    cat_amounts = defaultdict(lambda: Decimal("0"))
    with open(history, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            assert row["is_synthetic"] == "TRUE", "Only synthetic data permitted"
            if row["review_status"] != "ACCEPTED" or row["transaction_type"] != "Sent":
                continue
            month = row["transaction_date"][:7] + "-01"
            category = row["category"]
            amount = Decimal(row["outflow_amount_inr"])
            month_counts[month] += 1
            month_amounts[month] += amount
            cat_counts[(month, category)] += 1
            cat_amounts[(month, category)] += amount
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "monthly.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["month", "payment_count", "accepted_cash_outflow_inr"])
        for month in sorted(month_counts):
            writer.writerow([month, month_counts[month], str(month_amounts[month])])
    with (output_dir / "category_monthly.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["month", "category", "payment_count", "outflow_inr"])
        for month, cat in sorted(cat_counts):
            writer.writerow([month, cat, cat_counts[(month, cat)], str(cat_amounts[(month, cat)])])
    assert sum(month_amounts.values()) == sum(cat_amounts.values())
    print("PASS: monthly and category totals reconcile")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--history", default="data/synthetic/transactions_history.csv")
    p.add_argument("--output-dir", default="output")
    a = p.parse_args()
    run(a.history, a.output_dir)
