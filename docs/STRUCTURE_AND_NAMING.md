# Project structure and naming standards

Author: Vasiliy Zdanovskiy  
email: vasilyvz@gmail.com

## Directory tree

```
galaxies/                    # repository root
├── .github/
│   └── workflows/
│       └── ci.yml           # CI: lint, test, PyPI publish on release
├── data/
│   ├── in/                  # input data (uploaded or staged)
│   └── out/                 # output: generated datasets (parquet, csv)
├── docs/                    # project documentation (English)
│   ├── README.md
│   └── STRUCTURE_AND_NAMING.md
├── galaxies/                # main Python package (installable)
│   ├── __init__.py
│   └── collector.py
├── tests/
│   ├── __init__.py
│   └── test_*.py
├── .flake8
├── .gitignore
├── LICENSE
├── MANIFEST.in
├── projectid                # project id for tools (e.g. "galaxies")
├── pyproject.toml
└── README.md
```

## Placement

| What | Where |
|------|--------|
| Package code | `galaxies/` (top-level package directory) |
| Tests | `tests/` (mirror package layout if needed; `test_*.py`) |
| Documentation | `docs/` (English) |
| Input data | `data/in/` |
| Generated / output data | `data/out/` |
| Config / tooling | repo root (e.g. `pyproject.toml`, `.flake8`) |

## Naming

- **Files (Python):** `snake_case.py` (e.g. `collector.py`, `test_version.py`).
- **Directories:** `lowercase`, no underscores when avoidable (e.g. `galaxies`, `data`, `docs`).
- **Classes:** `PascalCase` (e.g. `GalaxyCatalog`).
- **Functions / methods:** `snake_case` (e.g. `collect_galaxy_data`, `to_pandas`).
- **Variables / parameters:** `snake_case` (e.g. `output_dir`, `base_name`).
- **Constants:** `UPPER_SNAKE_CASE` or `snake_case` for module-level config.
- **Private:** leading `_` for module-private (e.g. `_internal_helper`).

## Code style

- Docstrings and comments: **English**.
- Max file size: **350–400 lines**; split into facade + smaller modules if larger.
- One (main) class per file; exceptions/enums may share a file.
- Run **black**, **flake8**, **mypy** after changes; **code_mapper** after batches of edits.
