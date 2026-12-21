"""Reusable data-cleaning, auditing, and EDA helper utilities for the
FedEx Logistics (SCMS Delivery History) analysis project.
"""

from __future__ import annotations

import os
from typing import Iterable, Optional

import numpy as np
import pandas as pd


DEFAULT_CANDIDATE_PATHS = (
    "data/SCMS_Delivery_History_Dataset.csv",
    "../data/SCMS_Delivery_History_Dataset.csv",
    "SCMS_Delivery_History_Dataset.csv",
    "/content/SCMS_Delivery_History_Dataset.csv",
)

TEXT_PLACEHOLDERS = (
    "N/A",
    "NA",
    "Not Applicable",
    "N/A - From RDC",
    "Pre-PQ Process",
    "Date Not Captured",
    "Weight Captured Separately",
    "Freight Included in Commodity Cost",
    "Invoiced Separately",
)


DEFAULT_GITHUB_RAW_URL = (
    "https://raw.githubusercontent.com/sunilsai8247/fedex-logistics-eda/"
    "main/data/SCMS_Delivery_History_Dataset.csv"
)


def load_scms_dataset(
    csv_path: Optional[str] = None,
    candidate_paths: Iterable[str] = DEFAULT_CANDIDATE_PATHS,
    github_raw_url: str = DEFAULT_GITHUB_RAW_URL,
) -> pd.DataFrame:
    """Load the SCMS CSV dataset with local, GitHub raw URL, and Colab fallbacks.

    Raises:
        FileNotFoundError: If no dataset file is found or downloaded.
    """
    paths_to_try = [csv_path] if csv_path else []
    paths_to_try.extend(candidate_paths)

    for path in paths_to_try:
        if path and os.path.isfile(path):
            # keep_default_na=True parses literal 'N/A' into NaN; we audit
            # domain placeholder strings separately in audit_data_quality().
            return pd.read_csv(path, keep_default_na=True, low_memory=False)

    # Automatic fallback: read directly from the public GitHub repository
    if github_raw_url:
        try:
            return pd.read_csv(github_raw_url, keep_default_na=True, low_memory=False)
        except Exception:
            pass

    raise FileNotFoundError(
        "Could not locate SCMS_Delivery_History_Dataset.csv. Checked: "
        + ", ".join(p for p in paths_to_try if p)
    )


def audit_data_quality(df: pd.DataFrame) -> pd.DataFrame:
    """Return a column-level audit of true NaNs, text placeholders, and See ASN/DN pointers."""
    records = []
    n_rows = len(df)

    for col in df.columns:
        series = df[col]
        null_count = int(series.isna().sum())
        str_series = series.dropna().astype(str).str.strip()

        placeholder_counts = {}
        for token in TEXT_PLACEHOLDERS:
            count = int((str_series == token).sum())
            if count > 0:
                placeholder_counts[token] = count

        see_asn_count = int(str_series.str.startswith("See ASN").sum())
        see_dn_count = int(str_series.str.startswith("See DN").sum())
        if see_asn_count:
            placeholder_counts["See ASN*"] = see_asn_count
        if see_dn_count:
            placeholder_counts["See DN*"] = see_dn_count

        placeholder_total = sum(placeholder_counts.values())
        records.append(
            {
                "Column": col,
                "Dtype": str(series.dtype),
                "Unique_NonNull": int(series.nunique(dropna=True)),
                "True_NaN": null_count,
                "NaN_Pct": round(100.0 * null_count / max(n_rows, 1), 2),
                "Placeholder_Count": placeholder_total,
                "Placeholder_Breakdown": "; ".join(
                    f"{k}={v}" for k, v in placeholder_counts.items()
                )
                or "-",
            }
        )

    return pd.DataFrame(records)


def clean_numeric_with_flag(df: pd.DataFrame, col: str, new_col: str) -> pd.Series:
    """Parse a numeric column stored with text notes into float without dropping rows."""
    cleaned = pd.to_numeric(df[col], errors="coerce")
    df[new_col] = cleaned
    return cleaned


def parse_mixed_date(series: pd.Series) -> pd.Series:
    """Parse date columns containing mixed formats and text placeholders safely."""
    try:
        return pd.to_datetime(series, format="mixed", errors="coerce")
    except (TypeError, ValueError):
        return pd.to_datetime(series, errors="coerce")


def wrangle_scms_data(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Create an analysis-ready copy of the SCMS dataset while preserving raw columns."""
    df = raw_df.copy()

    # Standardize true missing values in categorical fields without discarding rows
    df["Shipment Mode"] = df["Shipment Mode"].fillna("Unknown")
    df["Dosage"] = df["Dosage"].fillna("Not Applicable")

    # Preserve raw date columns and create parsed datetime columns
    date_mappings = {
        "PQ First Sent to Client Date": "PQ_Sent_Date",
        "PO Sent to Vendor Date": "PO_Sent_Date",
        "Scheduled Delivery Date": "Scheduled_Date",
        "Delivered to Client Date": "Delivered_Date",
        "Delivery Recorded Date": "Recorded_Date",
    }
    for src, dst in date_mappings.items():
        if src in df.columns:
            df[dst] = parse_mixed_date(df[src])

    # Numeric conversion for mixed string/numeric logistics cost & weight columns
    clean_numeric_with_flag(df, "Weight (Kilograms)", "Weight_kg_num")
    clean_numeric_with_flag(df, "Freight Cost (USD)", "Freight_USD_num")

    # Flag freight cost billing category for transparent reporting
    def _freight_note(val: object) -> str:
        text = str(val)
        if text == "Freight Included in Commodity Cost":
            return "Included in Commodity"
        if text == "Invoiced Separately":
            return "Invoiced Separately"
        if text.startswith("See ASN") or text.startswith("See DN"):
            return "Consolidated (See ASN/DN)"
        return "Reported Numeric"

    df["Freight_Status"] = df["Freight Cost (USD)"].apply(_freight_note)

    # Preserve raw insurance and create median-imputed copy for multivariate plots
    df["Insurance_Imputed_USD"] = df["Line Item Insurance (USD)"].fillna(
        df.groupby("Product Group")["Line Item Insurance (USD)"].transform("median")
    )
    df["Insurance_Imputed_USD"] = df["Insurance_Imputed_USD"].fillna(
        df["Line Item Insurance (USD)"].median()
    )

    # Feature engineering: delivery performance and lead times
    df["Delivery_Delay_Days"] = (df["Delivered_Date"] - df["Scheduled_Date"]).dt.days
    df["Delivery_Status"] = np.where(
        df["Delivery_Delay_Days"] > 0,
        "Delayed",
        np.where(df["Delivery_Delay_Days"] < 0, "Early", "On-Time"),
    )
    df["Is_Delayed"] = (df["Delivery_Delay_Days"] > 0).astype(int)
    df["PO_to_Scheduled_Days"] = (df["Scheduled_Date"] - df["PO_Sent_Date"]).dt.days
    df["Recording_Lag_Days"] = (df["Recorded_Date"] - df["Delivered_Date"]).dt.days

    # Time features from scheduled delivery date
    df["Scheduled_Year"] = df["Scheduled_Date"].dt.year
    df["Scheduled_Quarter"] = "Q" + df["Scheduled_Date"].dt.quarter.astype(str)
    df["Scheduled_Month"] = df["Scheduled_Date"].dt.month

    # Cost-efficiency ratios (safe division avoiding inf)
    df["Freight_Per_Kg"] = np.where(
        df["Weight_kg_num"] > 0,
        df["Freight_USD_num"] / df["Weight_kg_num"],
        np.nan,
    )
    df["Insurance_Pct_of_Value"] = np.where(
        df["Line Item Value"] > 0,
        100.0 * df["Line Item Insurance (USD)"] / df["Line Item Value"],
        np.nan,
    )

    return df


def delivery_performance_table(
    df: pd.DataFrame, group_col: str, min_shipments: int = 1
) -> pd.DataFrame:
    """Summarize total shipments, on-time/early %, delay %, and avg delay days by group."""
    grouped = (
        df.groupby(group_col, dropna=False)
        .agg(
            Total_Shipments=("ID", "count"),
            Delayed_Count=("Is_Delayed", "sum"),
            Avg_Delay_All_Days=("Delivery_Delay_Days", "mean"),
            Total_Value_USD=("Line Item Value", "sum"),
        )
        .reset_index()
    )

    grouped = grouped[grouped["Total_Shipments"] >= min_shipments].copy()
    grouped["OnTime_or_Early_Count"] = grouped["Total_Shipments"] - grouped["Delayed_Count"]
    grouped["OnTime_or_Early_Pct"] = (
        100.0 * grouped["OnTime_or_Early_Count"] / grouped["Total_Shipments"]
    ).round(2)
    grouped["Delay_Rate_Pct"] = (
        100.0 * grouped["Delayed_Count"] / grouped["Total_Shipments"]
    ).round(2)

    delayed_only = (
        df[df["Is_Delayed"] == 1]
        .groupby(group_col)["Delivery_Delay_Days"]
        .mean()
        .rename("Avg_Delay_When_Late_Days")
    )
    grouped = grouped.merge(delayed_only, on=group_col, how="left")
    return grouped.sort_values(by=["Delay_Rate_Pct", "Total_Shipments"], ascending=[False, False])
