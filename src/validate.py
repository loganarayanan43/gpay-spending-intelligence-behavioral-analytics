"""Validate privacy-safe synthetic transaction CSV files."""
import argparse
import csv
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path

def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def check(rows):
    ids = set()
    outflow = Decimal("0")
    sent = received = 0
    for index, row in enumerate(rows, 2):
        uid = row["upi_transaction_id"]
        assert uid.isdigit() and len(uid) == 12 and uid.startswith("990000"), f"invalid fake ID at row {index}"
        assert uid not in ids, f"duplicate canonical ID at row {index}"
        ids.add(uid)
        date.fromisoformat(row["transaction_date"])
        assert row["transaction_type"] in {"Sent", "Received"}
        assert row["review_status"] == "ACCEPTED"
        assert row["is_synthetic"] == "TRUE", "Refusing nonsynthetic data"
        assert row["counterparty"].strip()
        value = Decimal(row["amount_inr"])
        assert value > 0
        if row["transaction_type"] == "Sent":
            sent += 1
            assert Decimal(row["outflow_amount_inr"]) == value
            assert Decimal(row["inflow_amount_inr"]) == 0
            outflow += value
        else:
            received += 1
            assert Decimal(row["inflow_amount_inr"]) == value
            assert Decimal(row["outflow_amount_inr"]) == 0
    return {"count": len(rows), "sent": sent, "received": received, "outflow_inr": str(outflow)}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--history", default="data/synthetic/transactions_history.csv")
    p.add_argument("--august", default="data/holdout/transactions_august.csv")
    args = p.parse_args()
    h, a = load(args.history), load(args.august)
    assert set(x["upi_transaction_id"] for x in h).isdisjoint(x["upi_transaction_id"] for x in a)
    assert all(x["transaction_date"] < "2026-08-01" for x in h)
    assert all("2026-08-01" <= x["transaction_date"] <= "2026-08-31" for x in a)
    print("Historical:", check(h))
    print("August:", check(a))
    print("PASS: isolated, canonical synthetic data")

if __name__ == "__main__":
    main()
