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
