# galaxies

Python package.

**Author:** Vasiliy Zdanovskiy — vasilyvz@gmail.com

## Install

```bash
pip install galaxies
```

From source:

```bash
git clone https://github.com/vasilyvz/galaxies.git
cd galaxies
pip install -e .
```

For data download (Vizier, SDSS), install the optional dependency:

```bash
pip install galaxies[data]
```

For MaNGA IFU 2D maps (velocity + dispersion via Marvin):

```bash
pip install galaxies[ifu]
# then: from galaxies.manga_ifu import get_manga_ifu_data; v, s = get_manga_ifu_data('8485-1901')
```

Then run:

```bash
python -m galaxies.collector
```

Output is written to `data/out/` (L2_Galaxy_Dataset.parquet, .csv).

## Development

```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -e ".[dev]"
black galaxies tests
flake8 galaxies tests
mypy galaxies
pytest
```

## License

MIT — see [LICENSE](LICENSE).

## Links

- [PyPI](https://pypi.org/project/galaxies/)
- [GitHub](https://github.com/vasilyvz/galaxies)
