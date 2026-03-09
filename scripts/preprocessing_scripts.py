"""
Preprocessing and QA: load all catalogs, deduplicate, check ranges, document missing.

Run from project root: python scripts/preprocessing_scripts.py

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

import sys
from pathlib import Path

_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

import pandas as pd  # noqa: E402

from galaxies.qa import load_all_catalogs, deduplicate, run_qa  # noqa: E402


def main() -> None:
    """Run QA and write combined dataset + missing-params report to data/."""
    data_root = Path("data")
    report = run_qa(data_root)
    print("QA report:")
    print("  Total rows (before dedup):", report["total_rows"])
    print("  After dedup:", report["after_dedup"])
    print("  Duplicates removed:", report.get("duplicates_removed", 0))
    for w in report.get("range_check", {}).get("warnings", []):
        print("  Warning:", w)
    if report.get("missing"):
        missing_path = data_root / "metadata" / "missing_parameters.csv"
        missing_path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(report["missing"]).to_csv(missing_path, index=False)
        print("  Missing parameters written to metadata/missing_parameters.csv")
    if report["after_dedup"] > 0:
        df = load_all_catalogs(data_root)
        df = deduplicate(df)
        for col in df.columns:
            if df[col].dtype == object:
                df[col] = df[col].astype(str)
        out_dir = data_root / "out"
        out_dir.mkdir(parents=True, exist_ok=True)
        combined = out_dir / "L2_Galaxy_Dataset_combined.parquet"
        df.to_parquet(combined, index=False)
        df.to_csv(out_dir / "L2_Galaxy_Dataset_combined.csv", index=False)
        print("  Combined dataset:", combined, "rows:", len(df))


if __name__ == "__main__":
    main()
