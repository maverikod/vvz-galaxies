"""
Catalog definitions for L2 galaxy data collection (Vizier IDs, sources, schema).

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from typing import Any, Optional

# Categories per spec: sparc_extension, elliptical, clusters, dwarf_galaxies, lenses
# Each entry: vizier_id (or None for SDSS), category, type_label, source_url, rename_map
CATALOGS = [
    {
        "name": "SPARC",
        "vizier_id": "J/AJ/152/157/table1",
        "category": "sparc_extension",
        "type_label": "Spiral",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2016AJ....152..157L",
        "rename": {"Name": "id", "Dist": "dist_mpc", "Vflat": "v_kin"},
    },
    {
        "name": "ATLAS3D",
        "vizier_id": "J/MNRAS/413/813",
        "category": "elliptical",
        "type_label": "Elliptical",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2011MNRAS.413..813C",
        "rename": {"Gal": "id", "NED-D": "dist_mpc"},
    },
    {
        "name": "MCXC",
        "vizier_id": "J/A+A/534/A109",
        "category": "clusters",
        "type_label": "Cluster",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2011A%26A...534A.109P",
        "rename": {"MCXC": "id", "z": "redshift", "M500": "mass"},
    },
    {
        "name": "Planck_PSZ2",
        "vizier_id": "J/A+A/594/A27",
        "category": "clusters",
        "type_label": "Cluster",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2016A%26A...594A..27P",
        "rename": {"NAME": "id", "REDSHIFT": "redshift", "M500": "mass"},
    },
    {
        "name": "BH_masses_Zaw2020",
        "vizier_id": "J/ApJ/897/111",
        "category": "elliptical",
        "type_label": "AGN_BH",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2020ApJ...897..111Z",
        "rename": {"Name": "id", "z": "redshift", "logMBH": "log_bh_mass"},
    },
    {
        "name": "SL2S_lenses",
        "vizier_id": "J/ApJ/777/97/table6",
        "category": "lenses",
        "type_label": "Lens",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2013ApJ...777...97S",
        "rename": {"SL2S": "id", "z": "redshift"},
    },
    {
        "name": "LocalGroup_dwarfs",
        "vizier_id": "J/AJ/133/715",
        "category": "dwarf_galaxies",
        "type_label": "Dwarf",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2007AJ....133..715M",
        "rename": {"Name": "id", "Dist": "dist_mpc", "Vhel": "v_kin"},
    },
    # UDG and BCG extensions (see docs/DATA_GAPS.md)
    {
        "name": "SMUDGes_UDG",
        "vizier_id": "J/ApJS/267/27",
        "category": "dwarf_galaxies",
        "type_label": "UDG",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2023ApJS..267...27K",
        "rename": {"Name": "id", "z": "redshift"},
    },
    {
        "name": "Dragonfly_Wide",
        "vizier_id": "J/ApJ/909/74",
        "category": "dwarf_galaxies",
        "type_label": "LowSB",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2021ApJ...909...74D",
        "rename": {},
    },
    {
        "name": "Coma_GMP",
        "vizier_id": "VII/42A",
        "category": "clusters",
        "type_label": "BCG_Coma",
        "source_url": "https://ui.adsabs.harvard.edu/abs/1989gfc..book.....G",
        "rename": {"GMP": "id"},
    },
]

# SDSS/MaNGA: not in Vizier, query via astroquery
SDSS_MANGA = {
    "name": "SDSS_MaNGA",
    "category": "sparc_extension",
    "type_label": "MaNGA_General",
    "source_url": "https://www.sdss.org/dr17/manga/",
    "query": "SELECT TOP 4500 objid, ra, dec, z, i FROM Galaxy",
    "rename": {"objid": "id", "z": "redshift"},
}


def get_categories() -> list[str]:
    """Return ordered list of output categories per spec."""
    return [
        "sparc_extension",
        "elliptical",
        "clusters",
        "dwarf_galaxies",
        "lenses",
    ]


def get_catalog_by_name(name: str) -> Optional[dict[str, Any]]:
    """Return catalog config by name."""
    for c in CATALOGS:
        if c["name"] == name:
            return c
    if name == SDSS_MANGA["name"]:
        return SDSS_MANGA
    return None
