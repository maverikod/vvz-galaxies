"""
Download galaxy data from Vizier (SPARC, ATLAS3D, MCXC) and SDSS MaNGA.

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from pathlib import Path
from typing import Optional

import pandas as pd
from astroquery.sdss import SDSS
from astroquery.vizier import Vizier

# Allow full catalog download (5000+ rows)
Vizier.ROW_LIMIT = -1


def collect_galaxy_data(
    output_dir: Optional[Path] = None,
    base_name: str = "L2_Galaxy_Dataset",
) -> pd.DataFrame:
    """
    Fetch galaxy data from SPARC (spirals), ATLAS3D (ellipticals),
    MCXC (clusters), and SDSS MaNGA; unify schema and save to parquet/csv.

    :param output_dir: Directory for output files. Default: data/out relative to cwd.
    :param base_name: Base name for output files (without extension).
    :return: Combined DataFrame with unified columns where possible.
    """
    if output_dir is None:
        output_dir = Path("data/out")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # L2 data collection started
    # 1. SPARC (Spirals)
    sparc = Vizier.get_catalogs("J/AJ/152/157/table1")[0].to_pandas()
    sparc["type"] = "Spiral"
    sparc = sparc.rename(columns={"Name": "id", "Dist": "dist_mpc", "Vflat": "v_kin"})

    # 2. ATLAS3D (Ellipticals)
    atlas = Vizier.get_catalogs("J/MNRAS/413/813/table1")[0].to_pandas()
    atlas["type"] = "Elliptical"
    atlas = atlas.rename(columns={"Galaxy": "id", "D": "dist_mpc", "sigma": "v_kin"})

    # 3. MCXC (Clusters)
    clusters = Vizier.get_catalogs("B/mcxc/mcxc")[0].to_pandas()
    clusters["type"] = "Cluster"
    clusters = clusters.rename(columns={"MCXC": "id", "z": "redshift", "M500": "mass"})

    # 4. SDSS MaNGA (~4500 galaxies)
    manga_query = "SELECT TOP 4500 objid, ra, dec, z, i FROM Galaxy"
    manga = SDSS.query_sql(manga_query).to_pandas()
    manga["type"] = "MaNGA_General"
    manga = manga.rename(columns={"objid": "id", "z": "redshift"})

    frames = [sparc, atlas, clusters, manga]
    full_dataset = pd.concat(frames, ignore_index=True)
    full_dataset = full_dataset.drop_duplicates(subset=["id"])

    if "dist_mpc" in full_dataset.columns:
        full_dataset = full_dataset[full_dataset["dist_mpc"] > 0]

    parquet_path = output_dir / f"{base_name}.parquet"
    csv_path = output_dir / f"{base_name}.csv"
    full_dataset.to_parquet(parquet_path, index=False)
    full_dataset.to_csv(csv_path, index=False)

    return full_dataset


def main() -> None:
    """Run data collection and print summary."""
    print("--- L2 data collection started ---")
    df = collect_galaxy_data()
    print("Collection finished. Total objects:", len(df))
    print("Files written to data/out (L2_Galaxy_Dataset.parquet, .csv)")


if __name__ == "__main__":
    main()
