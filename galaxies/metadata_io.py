"""
Write metadata (catalog_sources.csv, parameter_descriptions.csv) and data/README per TZ.

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from pathlib import Path
from typing import Any

import pandas as pd

from galaxies.catalog_config import CATALOGS, SDSS_MANGA, get_categories

PARAMETER_DESCRIPTIONS = [
    ("id", "—", "Object identifier (original or generated)"),
    ("ra", "deg", "Right ascension"),
    ("dec", "deg", "Declination"),
    ("redshift", "—", "Redshift z"),
    ("dist_mpc", "Mpc", "Distance in megaparsecs"),
    ("v_kin", "km/s", "Rotation velocity or velocity dispersion"),
    ("mass", "M_sun or M500", "Stellar or cluster mass"),
    ("log_bh_mass", "log10(M_BH/M_sun)", "Black hole mass (log)"),
    ("type", "—", "Galaxy/cluster type label"),
    ("source_catalog", "—", "Catalog of origin"),
]


def write_catalog_sources(
    metadata_dir: Path,
    stats: list[dict[str, Any]],
) -> None:
    """Write metadata/catalog_sources.csv from collect_all stats and config."""
    rows = []
    for c in CATALOGS:
        row = {
            "catalog_name": c["name"],
            "category": c["category"],
            "source_url": c["source_url"],
            "vizier_id": c.get("vizier_id", ""),
            "object_count": 0,
        }
        for s in stats:
            if s.get("catalog") == c["name"]:
                row["object_count"] = s.get("count", 0)
                break
        rows.append(row)
    row_sdss = {
        "catalog_name": SDSS_MANGA["name"],
        "category": SDSS_MANGA["category"],
        "source_url": SDSS_MANGA["source_url"],
        "vizier_id": "SDSS",
        "object_count": 0,
    }
    for s in stats:
        if s.get("catalog") == SDSS_MANGA["name"]:
            row_sdss["object_count"] = s.get("count", 0)
            break
    rows.append(row_sdss)
    df = pd.DataFrame(rows)
    path = metadata_dir / "catalog_sources.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def write_parameter_descriptions(metadata_dir: Path) -> None:
    """Write metadata/parameter_descriptions.csv."""
    df = pd.DataFrame(
        PARAMETER_DESCRIPTIONS,
        columns=["parameter", "unit", "description"],
    )
    path = metadata_dir / "parameter_descriptions.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def write_data_readme(
    data_root: Path,
    stats: list[dict[str, Any]],
) -> None:
    """Write data/README.md: catalogs, links, parameter summary, object counts."""
    lines = [
        "# L2 Galaxy Data (TZ)",
        "",
        "Observational galaxy data for L2 scale analysis.",
        "",
        "## Catalogs used",
        "",
        "| Catalog | Category | Objects | Source |",
        "|---------|----------|---------|--------|",
    ]
    for c in CATALOGS:
        n = 0
        for s in stats:
            if s.get("catalog") == c["name"]:
                n = s.get("count", 0)
                break
        url = c["source_url"]
        lines.append(f"| {c['name']} | {c['category']} | {n} | [ref]({url}) |")
    n_sdss = 0
    for s in stats:
        if s.get("catalog") == SDSS_MANGA["name"]:
            n_sdss = s.get("count", 0)
            break
    sdss_name = SDSS_MANGA["name"]
    sdss_cat = SDSS_MANGA["category"]
    sdss_url = SDSS_MANGA["source_url"]
    lines.append(f"| {sdss_name} | {sdss_cat} | {n_sdss} | [ref]({sdss_url}) |")
    lines.extend(
        [
            "",
            "## Parameters",
            "",
            "See metadata/parameter_descriptions.csv for params, units, descriptions.",
            "",
            "## Structure",
            "",
        ]
    )
    for cat in get_categories():
        lines.append(f"- `{cat}/` — per-catalog parquet and csv")
    lines.extend(
        [
            "",
            "- metadata/catalog_sources.csv — catalog list and publication links",
            "",
        ]
    )
    (data_root / "README.md").write_text("\n".join(lines), encoding="utf-8")
