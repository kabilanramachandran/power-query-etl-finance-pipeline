# Results — Power Query ETL Pipeline for Finance Data

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Raw rows received:** 93
- **Duplicates removed:** 3
- **Rows with unparseable amount:** 0
- **Rows with unparseable date:** 76
- **Clean rows loaded:** 17
- **Clean total (AED):** 755510.59
- **Date range start:** 2026-01-01
- **Date range end:** 2026-12-11

## Interpretation

- Cleaning steps mirrored in powerquery.m: trim currency text, standardise dates, remove exact duplicates, quarantine unparseable rows instead of silently dropping them.
- Data-quality rate: 18.3% of raw rows loaded clean — report this with every refresh.

Full detail: `outputs/summary.csv`.
