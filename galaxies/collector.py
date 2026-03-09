"""
Download galaxy data from Vizier and SDSS (TZ L2): per-category folders.

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from pathlib import Path
from typing import Any, Optional, cast

import pandas as pd
from astroquery.sdss import SDSS
from astroquery.vizier import Vizier

from galaxies.catalog_config import CATALOGS, SDSS_MANGA, get_categories
from galaxies.metadata_io import (
    write_catalog_sources,
    write_data_readme,
    write_parameter_descriptions,
)

Vizier.ROW_LIMIT = -1


def _ensure_id_column(df: pd.DataFrame, catalog_name: str) -> pd.DataFrame:
    """Ensure DataFrame has 'id' column; create from index if missing."""
    if "id" not in df.columns and len(df) > 0:
        df = df.copy()
        df["id"] = [f"{catalog_name}_{i}" for i in range(len(df))]
    return df


def _rename_existing(df: pd.DataFrame, rename: dict[str, str]) -> pd.DataFrame:
    """Rename only columns that exist."""
    existing = {k: v for k, v in rename.items() if k in df.columns}
    return df.rename(columns=existing) if existing else df


def _fetch_vizier(catalog: dict[str, Any]) -> pd.DataFrame:
    """Fetch one catalog from Vizier."""
    vizier_id = catalog["vizier_id"]
    tables = Vizier.get_catalogs(vizier_id)
    if not tables:
        return pd.DataFrame()
    table_index = catalog.get("vizier_table", 0)
    df = tables[table_index].to_pandas()
    df["type"] = catalog["type_label"]
    df["source_catalog"] = catalog["name"]
    df = _rename_existing(df, cast(dict[str, str], catalog["rename"]))
    return _ensure_id_column(df, cast(str, catalog["name"]))


def _fetch_sdss_manga() -> pd.DataFrame:
    """Fetch SDSS MaNGA sample."""
    cfg = SDSS_MANGA
    result = SDSS.query_sql(cfg["query"])
    if result is None:
        return pd.DataFrame()
    df = result.to_pandas()
    df["type"] = cfg["type_label"]
    df["source_catalog"] = cfg["name"]
    df = _rename_existing(df, cast(dict[str, str], cfg["rename"]))
    return _ensure_id_column(df, cast(str, cfg["name"]))


def collect_all(
    data_root: Optional[Path] = None,
    skip_sdss: bool = False,
) -> list[dict[str, Any]]:
    """
    Fetch all catalogs and save per category (spec structure). Returns stats.

    :param data_root: Root directory (default data/). Creates category subdirs.
    :param skip_sdss: If True, do not run SDSS query (slower, needs network).
    :return: List of {catalog, count, path, error?} for each fetched catalog.
    """
    if data_root is None:
        data_root = Path("data")
    data_root = Path(data_root)
    for cat in get_categories():
        (data_root / cat).mkdir(parents=True, exist_ok=True)
    (data_root / "metadata").mkdir(parents=True, exist_ok=True)

    stats: list[dict[str, Any]] = []
    for catalog in CATALOGS:
        name = cast(str, catalog["name"])
        category = cast(str, catalog["category"])
        out_dir = data_root / category
        try:
            df = _fetch_vizier(catalog)
            if df.empty:
                stats.append(
                    {"catalog": name, "count": 0, "path": "", "error": "empty"}
                )
                continue
            base = str(name).replace("/", "_").replace(" ", "_")
            parquet_path = out_dir / f"{base}.parquet"
            csv_path = out_dir / f"{base}.csv"
            df.to_parquet(parquet_path, index=False)
            df.to_csv(csv_path, index=False)
            stats.append(
                {
                    "catalog": name,
                    "count": len(df),
                    "path": str(out_dir),
                    "parquet": str(parquet_path),
                }
            )
        except Exception as e:
            stats.append({"catalog": name, "count": 0, "path": "", "error": str(e)})

    if not skip_sdss:
        try:
            df = _fetch_sdss_manga()
            if not df.empty:
                category = str(SDSS_MANGA["category"])
                out_dir = data_root / category
                base = str(SDSS_MANGA["name"])
                parquet_path = out_dir / f"{base}.parquet"
                csv_path = out_dir / f"{base}.csv"
                df.to_parquet(parquet_path, index=False)
                df.to_csv(csv_path, index=False)
                stats.append(
                    {
                        "catalog": base,
                        "count": len(df),
                        "path": str(out_dir),
                        "parquet": str(parquet_path),
                    }
                )
            else:
                stats.append(
                    {
                        "catalog": SDSS_MANGA["name"],
                        "count": 0,
                        "path": "",
                        "error": "empty",
                    }
                )
        except Exception as e:
            stats.append(
                {
                    "catalog": SDSS_MANGA["name"],
                    "count": 0,
                    "path": "",
                    "error": str(e),
                }
            )

    return stats


def collect_galaxy_data(
    output_dir: Optional[Path] = None,
    base_name: str = "L2_Galaxy_Dataset",
) -> pd.DataFrame:
    """
    Legacy: single combined dataset into one folder (data/out or output_dir).

    Kept for backward compatibility. For full TZ structure use collect_all().
    """
    if output_dir is None:
        output_dir = Path("data/out")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    frames: list[pd.DataFrame] = []
    for catalog in CATALOGS[:4]:
        try:
            df = _fetch_vizier(catalog)
            if not df.empty:
                frames.append(df)
        except Exception:
            continue
    try:
        df = _fetch_sdss_manga()
        if not df.empty:
            frames.append(df)
    except Exception:
        pass

    if not frames:
        return pd.DataFrame()

    full = pd.concat(frames, ignore_index=True)
    if "id" in full.columns:
        full = full.drop_duplicates(subset=["id"])
    if "dist_mpc" in full.columns:
        full = full[full["dist_mpc"] > 0]

    full.to_parquet(output_dir / f"{base_name}.parquet", index=False)
    full.to_csv(output_dir / f"{base_name}.csv", index=False)
    return full


def main() -> None:
    """Run full TZ collection (per-category folders + metadata)."""
    print("--- L2 data collection (TZ) started ---")
    data_root = Path("data")
    stats = collect_all(data_root=data_root, skip_sdss=False)
    total = sum(s.get("count", 0) for s in stats)
    for s in stats:
        err = s.get("error", "")
        print(
            f"  {s['catalog']}: {s.get('count', 0)} objects"
            + (f" ({err})" if err else "")
        )
    print("Collection finished. Total objects:", total)
    meta_dir = data_root / "metadata"
    write_catalog_sources(meta_dir, stats)
    write_parameter_descriptions(meta_dir)
    write_data_readme(data_root, stats)
    print("Metadata written: data/metadata/, data/README.md")
    print("Output: data/sparc_extension/, data/elliptical/, data/clusters/,")
    print("  data/dwarf_galaxies/, data/lenses/")


if __name__ == "__main__":
    main()
