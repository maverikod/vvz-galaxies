"""
Download L2 galaxy data (TZ): run collector and write per-category data + metadata.

Run from project root: python scripts/download_scripts.py
Or: python -m galaxies.collector

Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
"""

from pathlib import Path

# Ensure project root is on path
import sys

_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from galaxies.collector import main  # noqa: E402

if __name__ == "__main__":
    main()
