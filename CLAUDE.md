# CLAUDE.md

Project-wide rules for working in this repository.

## Rules

- Use **pandas** for tabular data unless the assignment explicitly requires something else.
- Use **matplotlib** for plotting (via the `viz_library` package where applicable).
- Run tests with `pytest -q`.
- Never commit secrets, credentials, `.env` files, generated caches (`__pycache__/`, `.pytest_cache/`), or large raw datasets.
- Do not hard-code local file paths; accept paths/data as parameters.
- Preserve backward compatibility with existing code unless the assignment requires otherwise.
- Use clear names, type hints, and docstrings for public functions.
- Keep functions focused and avoid unnecessary duplication.
- Verify all outputs (inspect returned objects, titles, labels, data) rather than assuming successful execution means correct behavior.
- Make small, reviewable commits.
- Keep this file concise and never place secrets in it.
- The `src/viz_library/` package source is capped at **200 physical lines total**; keep additions there minimal and reuse helpers instead of duplicating code.

## Architecture

```
fintech-customer-analytics/
├── CLAUDE.md
├── README.md
├── pyproject.toml
├── fintech_customer_analytics_updated.ipynb   # original notebook analysis
├── *.png                                       # notebook-generated charts
├── src/
│   └── viz_library/       # reusable matplotlib visualization package
│       ├── __init__.py    # public API exports
│       ├── standards.py   # VizStandards defaults + use_style() context manager
│       └── plots.py       # line_plot, bar_plot, scatter_plot, histogram
├── tests/
│   ├── conftest.py
│   ├── test_standards.py
│   └── test_plots.py
└── examples/
    └── basic_usage.py     # generated-data demo, writes to examples/generated-output/ (gitignored)
```

## Commands

Install (editable):
```bash
python -m pip install -e ".[dev]"
```

Run tests:
```bash
pytest -q
```

Run the example:
```bash
python examples/basic_usage.py
```

Build a distributable package:
```bash
python -m pip install build
python -m build
```
