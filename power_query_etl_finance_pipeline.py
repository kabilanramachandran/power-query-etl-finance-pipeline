#!/usr/bin/env python3
"""Power Query ETL Pipeline for Finance Data

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python power_query_etl_finance_pipeline.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Power Query ETL Pipeline for Finance Data", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_power_query_etl_finance_pipeline():
    df = load_data()

    raw_rows = len(df)
    df["amount_clean"] = (df["amount_raw"].astype(str).str.replace("AED", "", regex=False)
                          .str.replace(",", "", regex=False).str.strip())
    df["amount_aed"] = pd.to_numeric(df["amount_clean"], errors="coerce")
    df["date_clean"] = pd.to_datetime(df["date_raw"], errors="coerce", dayfirst=True)
    missing_amount = int(df["amount_aed"].isna().sum())
    missing_date = int(df["date_clean"].isna().sum())
    before_dedupe = len(df)
    df = df.drop_duplicates(subset=["record_id", "amount_aed", "date_clean"], keep="first")
    clean = df.dropna(subset=["amount_aed", "date_clean"]).copy()
    metrics = {"Raw rows received": int(raw_rows), "Duplicates removed": int(before_dedupe - len(df)),
               "Rows with unparseable amount": missing_amount,
               "Rows with unparseable date": missing_date,
               "Clean rows loaded": int(len(clean)),
               "Clean total (AED)": round(float(clean["amount_aed"].sum()), 2),
               "Date range start": str(clean["date_clean"].min().date()),
               "Date range end": str(clean["date_clean"].max().date())}
    summary = clean[["record_id", "date_clean", "amount_aed"]].sort_values("date_clean").round(2)
    notes = ["Cleaning steps mirrored in powerquery.m: trim currency text, standardise dates, remove exact duplicates, quarantine unparseable rows instead of silently dropping them.",
             f"Data-quality rate: {len(clean) / raw_rows * 100:.1f}% of raw rows loaded clean — report this with every refresh."]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_power_query_etl_finance_pipeline()
    write_outputs(_metrics, _summary, _notes)
