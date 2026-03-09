# L2 Galaxy Data (TZ)

Observational galaxy data for L2 scale analysis.

## Catalogs used

| Catalog | Category | Objects | Source |
|---------|----------|---------|--------|
| SPARC | sparc_extension | 175 | [ref](https://ui.adsabs.harvard.edu/abs/2016AJ....152..157L) |
| ATLAS3D | elliptical | 871 | [ref](https://ui.adsabs.harvard.edu/abs/2011MNRAS.413..813C) |
| MCXC | clusters | 1743 | [ref](https://ui.adsabs.harvard.edu/abs/2011A%26A...534A.109P) |
| Planck_PSZ2 | clusters | 1653 | [ref](https://ui.adsabs.harvard.edu/abs/2016A%26A...594A..27P) |
| BH_masses_Zaw2020 | elliptical | 597 | [ref](https://ui.adsabs.harvard.edu/abs/2020ApJ...897..111Z) |
| SL2S_lenses | lenses | 61 | [ref](https://ui.adsabs.harvard.edu/abs/2013ApJ...777...97S) |
| LocalGroup_dwarfs | dwarf_galaxies | 194 | [ref](https://ui.adsabs.harvard.edu/abs/2007AJ....133..715M) |
| SDSS_MaNGA | sparc_extension | 4500 | [ref](https://www.sdss.org/dr17/manga/) |

**NSA / SDSS bulk:** https://data.sdss.org. Data gaps and future sources: see project `docs/DATA_GAPS.md`.

## Parameters

See metadata/parameter_descriptions.csv for params, units, descriptions.

## Structure

- `sparc_extension/` — per-catalog parquet and csv
- `elliptical/` — per-catalog parquet and csv
- `clusters/` — per-catalog parquet and csv
- `dwarf_galaxies/` — per-catalog parquet and csv
- `lenses/` — per-catalog parquet and csv

- metadata/catalog_sources.csv — catalog list and publication links
