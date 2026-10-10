# Local setup — synthetic-only project

## Python demo

Requires Python 3.10+ and no external Python packages.

```powershell
python -m unittest discover -s tests -v
python -m src.validate --history data/synthetic/transactions_history.csv --august data/holdout/transactions_august.csv
python -m src.forecast --monthly data/synthetic/monthly_expected.csv
python -m src.build_marts --history data/synthetic/transactions_history.csv --output-dir output
```

The `output/` folder is intentionally ignored by Git. Do not copy real payment statements into this repository.

## Optional PostgreSQL

The SQL under `sql/001_synthetic_demo.sql` creates a demonstration schema **only**. Use a new local database such as `gpay_synthetic_demo` and run the SQL there; never execute against your genuine `gpay_analytics` production project.

The included SQL specifies a small synthetic table/view as reference. For importing the wide transaction CSV, first create a staging mapping or load to Power BI directly; do not assume its 22-field header can be loaded into the smaller table without mapping.

## XLSX parser tests
Illustrative two-row synthetic statement XLSX files are available in the separately downloadable ZIP from the project conversation. These XLSX examples are not yet part of the GitHub repository and are not guaranteed to match exact live n8n parser layout.

## Real n8n workflows
Public-safe Workflow A/B JSON files are not included yet. Review and sanitize original exports in a local, private folder before adding them.
