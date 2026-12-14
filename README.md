# Machine Learning for Health and Lifestyle Analysis
### Applied Case Studies Using NLSY97 Data
**Katherine Xie**
<br>
Rice University · CMOR 438 · Fall 2026

## Project Overview

This project investigates relationships between physical activity, health, occupation, lifestyle behaviors, and sleep using data from the National Longitudinal Survey of Youth 1997 (NLSY97).

The project consists of three case studies (notebooks) covering supervised classification, unsupervised learning, and supervised regression through 11 machine learning algorithms.

## Scientific Questions

1. How much can physical activity participation information improve the prediction of chronic pain beyond baseline health and demographic information? (Notebook 01)

2. What lifestyle patterns distinguish office-oriented workers from workers in physically demanding occupations? (Notebook 02)

3. To what extent can physical activity and lifestyle behaviors explain differences in reported sleep duration? (Notebook 03)

## Case Studies and Algorithms

| Notebook | Learning Task | Student-Implemented Algorithms |
|---|---|---|
| [01 — Physical Activity and Chronic Pain](notebooks/01-physical-activity-chronic-pain-logistic-regression.ipynb) | Classification | Logistic regression, K-nearest neighbors, decision tree classifier, random forest, multilayer perceptron, AdaBoost |
| [02 — Occupational and Lifestyle Patterns](notebooks/02-occupational-lifestyle-clustering.ipynb) | Unsupervised learning | PCA, K-means, DBSCAN |
| [03 — Lifestyle and Sleep Duration](notebooks/03-lifestyle-sleep-duration-regression.ipynb) | Regression | Linear regression, decision tree regressor |

All 11 algorithms are implemented in [src/dsm_project/algorithms/student/](src/dsm_project/algorithms/student/) and imported into the notebooks.

## Main Findings

- **Chronic pain:** Adding physical activity participation information did not provide clear evidence of improved predictive performance beyond baseline health and demographic features.

- **Occupational lifestyles:** Physical activity participation was the primary characteristic distinguishing the discovered lifestyle profiles. However, substantial overlap remained between occupational groups, and cluster separation was weak.

- **Sleep duration:** The selected lifestyle behaviors provided limited predictive value for reported sleep duration. Neither regression model adequately captured individual variation.

Note that these findings are exploratory only and do not establish causation or justify clinical/practical deployment.

## Repository Structure

```text
.
├── .github/           # CI workflows and collaboration templates
├── artifacts/         # Generated model artifacts
├── configs/           # Dataset and task configurations
├── data/              # Data access instructions and synthetic fixtures
├── docs/              # Dataset cards and project documentation
├── notebooks/         # Three applied scientific case studies
├── scripts/           # Data preparation and environment setup
├── src/
│   └── dsm_project/   # Reusable machine learning package
│       ├── algorithms/
│       │   └── student/
│       ├── data/
│       └── evaluation/
├── tests/             # Unit and integration tests
├── pyproject.toml     # Package configuration and dependencies
└── uv.lock            # Locked dependency versions
```

Reference deployment and experiment infrastructure from the
original course template is retained for software verification.
It is separate from the three scientific investigations.

## Installation and Environment Setup

### Requirements

- Git
- uv
- Python 3.12 or a compatible version
- VS Code with Python and Jupyter extensions, or another
  compatible notebook editor

### Setup

Clone the repository:

```bash
git clone https://github.com/katherine-xie/NLSY97-Health-Lifestyle-ML-Project.git
cd NLSY97-Health-Lifestyle-ML-Project
```

Install the locked environment and register the notebook kernel:

```bash
uv python install
uv sync --locked
uv run python scripts/setup_project.py
```

## Data Access and Preparation

The project uses public-use NLSY97 survey data provided by the U.S. Bureau of Labor Statistics.

Respondent-level datasets are stored locally in `data/local/` and are excluded from GitHub.

Follow the instructions in [data/README.md](data/README.md) to obtain and prepare the two required data extracts.

Additional dataset documentation:

- [Original dataset card](docs/DATASET_CARD.md)
- [Expanded dataset card](docs/DATASET_CARD_EXPANDED.md)
- [Official NLS documentation](https://nlsinfo.org/)

## Running the Notebooks

After installing the environment and preparing the datasets:

1. Open the repository folder in VS Code.
2. Open one of the notebooks in `notebooks/`.
3. Select the NLSY97 project kernel or the project `.venv` environment.
4. Restart the kernel and run all cells in order.

## Testing and Verification

Run the following commands from the repository root:

```bash
uv run ruff check src tests scripts
uv run pytest -q
uv build
```

The tests examine algorithm correctness, input validation, data integration, package behavior, and notebook structure.

GitHub Actions automatically performs quality checks on pushes and pull requests.

Full notebook execution requires the prepared NLSY97 datasets and is optional in the default test suite.

To execute all three notebooks through pytest:

```bash
RUN_PROJECT_NOTEBOOKS=1 uv run pytest -q tests/test_notebooks.py
```

## Known Limitations

- Health and lifestyle measurements are self-reported.
- Complete-case selection may introduce selection bias.
- Survey sampling weights are not incorporated into the analyses.
- The selected predictors do not capture all relevant factors.
- Results may not generalize to other populations or time periods.
- Observational findings do not establish causation.

## Attribution and Licensing

This project builds upon the CMOR 438 / INDE 577 project template and teaching materials developed by Professor Randy Davila.

Course references are included within the individual notebooks. See [Course Package Provenance](docs/COURSE_PACKAGE_PROVENANCE.md) for additional attribution.

The software is distributed under the [MIT License](LICENSE). NLSY97 data are subject to official NLS access, citation, and redistribution guidance.