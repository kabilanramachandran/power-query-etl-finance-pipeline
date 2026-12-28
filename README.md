# Power Query ETL Pipeline for Finance Data

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Excel, VBA & Power Query · **Tools:** Power Query (M), Python (logic mirror)

## Problem
Finance data arrives with currency text, mixed date formats and duplicates that break every downstream report.

## What this project does
Documented Power Query cleaning steps with a Python mirror measuring duplicates, bad rows and clean-load rate.

## Method
1. Profile raw rows for duplicates and unparseable values.
2. Standardise amounts and dates; quarantine bad rows.
3. Report the clean-load rate with every refresh.

## How to run
```bash
pip install -r requirements.txt
python power_query_etl_finance_pipeline.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (93 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `power_query_etl_finance_pipeline.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `powerquery.m` — companion artefact
- `sample-workbook.xlsx` — sample workbook (synthetic data)

## Skills shown
Advanced Excel, VBA / Power Query, Financial modelling · Power Query (M), Python (logic mirror)

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Raw rows received: 93
- Duplicates removed: 3
- Rows with unparseable amount: 0
- Rows with unparseable date: 76
- Clean rows loaded: 17
- Clean total (AED): 755510.59

Full results: `outputs/results.md`.
