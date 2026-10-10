# Architecture — real design and synthetic demo

```mermaid
flowchart LR
  X["Synthetic XLSX samples"] --> A["Workflow A: n8n ETL"]
  A --> V{"Validate / classify / deduplicate"}
  V -->|accepted| T[("PostgreSQL canonical transactions")]
  V -->|conflict or reject| Q["Review / quality issues"]
  T --> B["Workflow B: analytics, forecast, evaluation"]
  B --> M[("PostgreSQL analytical marts")]
  M --> P["Power BI: 3-page report"]
```

## Workflow A
Google Drive/XLSX -> JavaScript two-row parsing -> validation/normalization -> deterministic classification -> strict UPI ID deduplication -> conflict isolation -> PostgreSQL. Record run metadata and reconcile accepted, rejected, and conflicting occurrences. **ETL** means transformations precede loading the canonical data.

## Workflow B
Scheduled/manual trigger -> Workflow A readiness gate -> accepted Sent ledger -> monthly/category metrics -> behaviour comparison/anomaly drivers -> backtest forecasting -> holdout issue/evaluation -> persisted analytical results -> Power BI. Its contract depends on trusted Workflow A data, not raw sheets.

## Important limits
This repository is a **synthetic demonstration**, not a copy of verified, executable n8n exports or a completed PBIX. The original implementation uses `gpay_v2` and `gpay_analytics_b` PostgreSQL schemas. Demo scripts use a **separate** synthetic namespace and avoid real source IDs.
