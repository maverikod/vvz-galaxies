# Data gaps and future sources

Author: Vasiliy Zdanovskiy  
email: vasilyvz@gmail.com

## 1. Ultra-diffuse galaxies (UDG)

**Missing:** Dragonfly Telephoto Array Survey — dedicated UDG catalog.

**Why important:** Long tail in L2; very low surface brightness (weak deficit).

**Options:**
- **SMUDGes** (Vizier J/ApJS/267/27): complete UDG catalog from SDSS DR9.
- **Dragonfly Wide Field Survey II** (Vizier J/ApJ/909/74): massive / low surface brightness galaxies.
- Dragonfly data access: https://www.dragonflytelescope.org/data-access.html (registration).

## 2. Full MaNGA IFU kinematics

**Missing:** Full MaNGA survey as 2D velocity + dispersion maps (not just metadata).

**What it gives:** 2D velocity field and 2D stellar dispersion — better than 1D rotation curves.

**How to use:** Package `sdss-marvin` + `galaxies.manga_ifu.get_manga_ifu_data(plateifu)`:
- Install: `pip install galaxies[ifu]` or `pip install sdss-marvin`.
- Example: `v_rot_map, sigma_map = get_manga_ifu_data('8485-1901')`.
- Marvin docs: https://sdss-marvin.readthedocs.io/

## 3. Large SDSS galaxy catalogs (millions)

**Missing:** Direct bulk download of full SDSS galaxy tables.

**Source:** https://data.sdss.org — bulk data and catalog files.

**NSA (NASA-Sloan Atlas):** Catalog and bulk data also via https://data.sdss.org (e.g. NSA columns in Marvin `Maps.nsa`).

## 4. Massive elliptical BCGs (Coma, Virgo)

**Missing:** Focused catalogs of brightest cluster galaxies in Coma and Virgo.

**Options:**
- **GMP catalogue** (Vizier VII/42A): galaxies in the Coma cluster.
- **BCG/ICL structural parameters** (e.g. J/ApJS/247/43): Kluge+2020, 170 clusters including Coma.
- **Virgo:** VCC (Virgo Cluster Catalogue) and related Vizier tables.

## Summary

| Gap              | Source / tool                          | Notes                          |
|------------------|----------------------------------------|--------------------------------|
| UDG              | SMUDGes J/ApJS/267/27, Dragonfly J/ApJ/909/74 | Vizier; Dragonfly site for raw data |
| MaNGA IFU 2D     | sdss-marvin + galaxies.manga_ifu       | `pip install galaxies[ifu]`     |
| SDSS bulk        | https://data.sdss.org                  | NSA, full catalogs             |
| Coma/Virgo BCG   | VII/42A, J/ApJS/247/43, VCC            | Vizier                         |
