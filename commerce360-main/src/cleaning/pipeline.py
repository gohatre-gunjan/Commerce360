"""Reproducible, auditable cleaning pipeline for invoice-line data."""
from __future__ import annotations
import json
import pandas as pd
import numpy as np
from src.config import CLEAN_PARQUET, OUTPUT_DIR, RAW_XLSX

CANONICAL = {
    "Invoice": "invoice_id", "InvoiceNo": "invoice_id", "StockCode": "stock_code",
    "Description": "description", "Quantity": "quantity", "InvoiceDate": "invoice_date",
    "Price": "unit_price", "UnitPrice": "unit_price", "Customer ID": "customer_id",
    "CustomerID": "customer_id", "Country": "country",
}


def load_raw(path=RAW_XLSX) -> pd.DataFrame:
    sheets = pd.read_excel(path, sheet_name=None, engine="openpyxl")
    return pd.concat(sheets.values(), ignore_index=True)


def profile(df: pd.DataFrame) -> dict:
    normalized = df.rename(columns=CANONICAL)
    dates = pd.to_datetime(normalized.get("invoice_date"), errors="coerce")
    return {
        "rows": int(len(df)), "columns": int(df.shape[1]),
        "memory_mb": round(df.memory_usage(deep=True).sum() / 1e6, 2),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing": {str(k): int(v) for k, v in df.isna().sum().items()},
        "unique": {str(k): int(v) for k, v in df.nunique(dropna=True).items()},
        "date_min": str(dates.min()), "date_max": str(dates.max()),
    }


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    x = df.rename(columns=CANONICAL).copy()
    start_rows = len(x)
    x["invoice_id"] = x["invoice_id"].astype("string").str.strip()
    x["stock_code"] = x["stock_code"].astype("string").str.strip().str.upper()
    x["description"] = x["description"].astype("string").str.strip().str.upper()
    x["country"] = x["country"].astype("string").str.strip().replace({"EIRE": "Ireland"})
    x["invoice_date"] = pd.to_datetime(x["invoice_date"], errors="coerce")
    x["quantity"] = pd.to_numeric(x["quantity"], errors="coerce")
    x["unit_price"] = pd.to_numeric(x["unit_price"], errors="coerce")
    x["customer_id"] = pd.to_numeric(x["customer_id"], errors="coerce").astype("Int64")
    x["is_cancelled"] = x["invoice_id"].str.upper().str.startswith("C", na=False)
    x["gross_revenue"] = x["quantity"] * x["unit_price"]
    invalid_core = x[["invoice_id", "stock_code", "invoice_date", "quantity", "unit_price"]].isna().any(axis=1)
    exact_dup = x.duplicated()
    non_sale = x["is_cancelled"] | (x["quantity"] <= 0) | (x["unit_price"] <= 0)
    missing_customer = x["customer_id"].isna()
    # Analysis model is customer-centric net fulfilled sales; returns/cancellations are retained separately in the audit.
    audit = x.assign(
        exclusion_reason=np.select(
            [exact_dup, invalid_core, non_sale, missing_customer],
            ["exact_duplicate", "invalid_core_field", "cancellation_or_return", "missing_customer"],
            default="retained",
        )
    )
    cleaned = x[~(exact_dup | invalid_core | non_sale | missing_customer)].copy()
    cleaned["customer_id"] = cleaned["customer_id"].astype("int64").astype(str)
    cleaned["invoice_date"] = cleaned["invoice_date"].dt.floor("s")
    cleaned["transaction_id"] = np.arange(1, len(cleaned) + 1, dtype=np.int64)
    counts = audit["exclusion_reason"].value_counts().to_dict()
    report = {
        "starting_rows": int(start_rows), "retained_rows": int(len(cleaned)),
        "removed_rows": int(start_rows - len(cleaned)), "exclusion_counts": {k: int(v) for k, v in counts.items()},
        "customers": int(cleaned.customer_id.nunique()), "orders": int(cleaned.invoice_id.nunique()),
        "products": int(cleaned.stock_code.nunique()), "revenue": float(cleaned.gross_revenue.sum()),
        "date_min": str(cleaned.invoice_date.min()), "date_max": str(cleaned.invoice_date.max()),
        "note": "Positive fulfilled sales with known customers; cancellations/returns remain quantified in the audit, not silently discarded.",
    }
    return cleaned, report


def run() -> tuple[pd.DataFrame, dict]:
    raw = load_raw()
    raw_profile = profile(raw)
    cleaned, cleaning_report = clean(raw)
    cleaned.to_parquet(CLEAN_PARQUET, index=False)
    (OUTPUT_DIR / "raw_profile.json").write_text(json.dumps(raw_profile, indent=2), encoding="utf-8")
    (OUTPUT_DIR / "cleaning_report.json").write_text(json.dumps(cleaning_report, indent=2), encoding="utf-8")
    return cleaned, cleaning_report


if __name__ == "__main__":
    _, result = run()
    print(json.dumps(result, indent=2))

