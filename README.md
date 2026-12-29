# Power Query ETL Pipeline for Finance Data

**Documented Power Query cleaning steps with a Python mirror measuring duplicates, bad rows and clean-load rate.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Excel, VBA & Power Query · Tools: Power Query (M), Python (logic mirror)

> Start with the visual, then dive into the method.

![Power Query ETL Pipeline for Finance Data — dashboard summary from sample data](outputs/dashboard.png)
*Visual summary from synthetic sample data, computed by the project code.*

![Power Query ETL Pipeline for Finance Data — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Raw rows received | 93 |
| Duplicates removed | 3 |
| Rows with unparseable amount | 0 |
| Rows with unparseable date | 76 |
| Clean rows loaded | 17 |
| Clean total (AED) | 755,511 |

> **Insight:** Data-quality rate: 18.3% of raw rows loaded clean — report this with every refresh.

## Why this matters
Finance data arrives with currency text, mixed date formats and duplicates that break every downstream report.

## Method
1. Profile raw rows for duplicates and unparseable values.
2. Standardise amounts and dates; quarantine bad rows.
3. Report the clean-load rate with every refresh.

## What this proves — work with me on
This project demonstrates Excel financial models with auditable formulas — and VBA month-end macros your team can import. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python power_query_etl_finance_pipeline.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (93 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `power_query_etl_finance_pipeline.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `powerquery.m` — companion artefact
- `sample-workbook.xlsx` — sample workbook (synthetic data)
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Advanced Excel, VBA / Power Query, Financial modelling · Power Query (M), Python (logic mirror)

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [excel-vba-month-end-macros](https://github.com/kabilanramachandran/excel-vba-month-end-macros) · [excel-three-statement-model](https://github.com/kabilanramachandran/excel-three-statement-model)
