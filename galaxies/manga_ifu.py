"""
MaNGA IFU: 2D velocity and dispersion maps via SDSS-Marvin (Maps).

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from typing import Any, Tuple

# Lazy import: marvin is optional (pip install sdss-marvin or galaxies[ifu])


def get_manga_ifu_data(plateifu: str) -> Tuple[Any, Any]:
    """
    Extract 2D velocity and stellar dispersion maps for a MaNGA galaxy.

    Uses Marvin Maps: H-alpha emission-line velocity and stellar sigma.
    Requires: pip install sdss-marvin (or galaxies[ifu]).

    :param plateifu: MaNGA plate-IFU id (e.g. '8485-1901').
    :return: (v_rot_map, sigma_map) — Marvin Map objects (value attribute = 2D array).
    """
    try:
        from marvin.tools import Maps
    except ImportError as e:
        raise ImportError(
            "MaNGA IFU requires sdss-marvin. Install with: pip install sdss-marvin"
        ) from e
    maps = Maps(plateifu=plateifu)
    v_rot_map = maps.emline_gvel_ha_6564  # H-alpha velocity map
    sigma_map = maps.stellar_sigma  # Stellar dispersion map
    return v_rot_map, sigma_map
