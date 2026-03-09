"""
QA: deduplication, value-range checks, document missing parameters.

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from pathlib import Path
from typing import Any

import pandas as pd


def load_all_catalogs(data_root: Path) -> pd.DataFrame:
    """Load all parquet files from data/*/ into one DataFrame."""
    frames = []
    for cat_dir in data_root.iterdir():
        if not cat_dir.is_dir() or cat_dir.name in ("metadata", "out", "in"):
            continue
        for p in cat_dir.glob("*.parquet"):
            try:
                df = pd.read_parquet(p)
                df["_file"] = p.name
                frames.append(df)
            except Exception:
                continue
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def deduplicate(df: pd.DataFrame, subset: str = "id") -> pd.DataFrame:
    """Remove duplicate rows by id (or first column if id missing)."""
    if df.empty:
        return df
    if subset in df.columns:
        return df.drop_duplicates(subset=[subset])
    if len(df.columns) > 0:
        return df.drop_duplicates(subset=[df.columns[0]])
    return df


def check_ranges(df: pd.DataFrame) -> dict[str, Any]:
    """Check value ranges; return report dict."""
    report: dict[str, Any] = {"ok": True, "warnings": []}
    if "dist_mpc" in df.columns:
        bad = (df["dist_mpc"] <= 0) & df["dist_mpc"].notna()
        if bad.any():
            report["warnings"].append(f"dist_mpc <= 0: {bad.sum()} rows")
    if "redshift" in df.columns:
        bad = (df["redshift"] < 0) | (df["redshift"] > 15)
        if bad.any():
            report["warnings"].append(f"redshift out of [0,15]: {bad.sum()} rows")
    if report["warnings"]:
        report["ok"] = False
    return report


def document_missing(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Per-column: fraction of non-null and count missing."""
    rows = []
    for col in df.columns:
        total = len(df)
        non_null = df[col].notna().sum()
        missing = total - non_null
        rows.append(
            {
                "parameter": col,
                "non_null_count": int(non_null),
                "missing_count": int(missing),
                "fill_fraction": round(non_null / total, 4) if total else 0,
            }
        )
    return rows


def run_qa(data_root: Path) -> dict[str, Any]:
    """Load all data, deduplicate, check ranges, document missing. Return report."""
    data_root = Path(data_root)
    df = load_all_catalogs(data_root)
    if df.empty:
        return {"total_rows": 0, "after_dedup": 0, "range_check": {}, "missing": []}
    n_before = len(df)
    df = deduplicate(df)
    n_after = len(df)
    range_report = check_ranges(df)
    missing_report = document_missing(df)
    return {
        "total_rows": n_before,
        "after_dedup": n_after,
        "duplicates_removed": n_before - n_after,
        "range_check": range_report,
        "missing": missing_report,
    }
