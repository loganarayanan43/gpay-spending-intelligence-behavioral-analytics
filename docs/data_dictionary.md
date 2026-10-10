# Synthetic transaction data dictionary

| Field | Meaning |
|---|---|
| `upi_transaction_id` | Fabricated 12-digit transaction key with a synthetic prefix |
| `transaction_date` | Date of payment |
| `transaction_type` | `Sent` or `Received` |
| `counterparty` | Fictional person/service or illustrative merchant |
| `amount_inr` | Positive simulated payment amount |
| `review_status` | `ACCEPTED` for canonical rows |
| `entity_type` | MERCHANT, SERVICE, FRIEND, FAMILY, etc. |
| `category` | Deterministic illustrative payment category |
| `payment_group` | LIKELY_SPENDING, FRIENDS_FAMILY, OTHER_PAYMENTS or INCOMING |
| `outflow_amount_inr` | Amount for Sent, otherwise zero |
| `inflow_amount_inr` | Amount for Received, otherwise zero |
| `scenario_tag` | Synthetic business scenario |
| `is_synthetic` | TRUE for every example |

**Cash outflow** counts accepted Sent payments, including Friends & Family transfers. It is not equivalent to verified consumption. Classification is rule-based; ambiguous purposes remain under review.

## Dataset windows
Historical: 2025-05-01 through 2026-07-31 (1,345 records, 1,007 Sent, 338 Received). August holdout: separate 111 records (85 Sent, 26 Received). These counts mirror a testing profile, *not* the genuine monetary values.
