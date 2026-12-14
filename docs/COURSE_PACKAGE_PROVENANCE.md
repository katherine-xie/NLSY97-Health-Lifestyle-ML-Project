# Course Package Provenance

## Original Course Materials

This project builds upon the Data Science and Machine Learning
Project Template developed by Professor Randy Davila for
CMOR 438 / INDE 577 at Rice University, Fall 2026.

Additional mathematical and instructional references are drawn
from the [course materials](https://github.com/RandyRDavila/Data-Science-Machine-Learning-Fall-2026).

Specific references are included in the individual notebooks.

## Inherited Components

The following components were inherited or adapted from the
original course template:

- Package structure and algorithm registry
- Configuration and data-loading interfaces
- Evaluation and experiment utilities
- Reference deployment and monitoring infrastructure
- GitHub workflows and collaboration templates

## Student Contributions

Project-specific contributions include:

- 11 machine learning algorithm implementations
- Unit tests for the implemented algorithms
- NLSY97 data preparation and integration scripts
- Synthetic data fixtures and integration tests
- Three scientific case-study notebooks
- Project-specific configurations and documentation
- Repository cleanup and reproducibility improvements

The core mathematical behavior of the student algorithms
is implemented using NumPy.

## Reproducibility

Project dependencies are declared in `pyproject.toml`
and locked in `uv.lock`.

The environment and package can be verified using:

```bash
uv sync --locked
uv run ruff check src tests scripts
uv run pytest -q
uv build
```

## Licensing

The original course template's MIT license and copyright
notice are preserved in the repository's `LICENSE` file.