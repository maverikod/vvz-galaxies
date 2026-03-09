"""Tests for package version and import.

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

import galaxies


def test_import_and_version() -> None:
    """Package imports and has __version__."""
    assert hasattr(galaxies, "__version__")
    assert isinstance(galaxies.__version__, str)
    parts = galaxies.__version__.split(".")
    assert len(parts) >= 2
    assert all(p.isdigit() for p in parts[:2])
