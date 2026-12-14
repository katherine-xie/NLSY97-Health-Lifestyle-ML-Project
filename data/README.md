# Data Access and Preparation

## Data Source

This project uses public-use data from the National Longitudinal Survey of Youth 1997 (NLSY97), provided by the U.S. Bureau of Labor Statistics.

- [NLS Investigator Tool](https://www.nlsinfo.org/investigator/pages/search) (Used to search for relevant variables and to download the custom data subset)
- [Official NLS documentation](https://nlsinfo.org/)

## Raw Datasets

Two custom NLSY97 datasets are required to run the notebooks:

| Dataset | Extraction Date | Rows | Columns |
|---|---|---:|---:|
| `nlsy97_raw_physical_activity_chronic_pain.csv` | November 14, 2026 | 8,984 | 23 |
| `nlsy97_raw_lifestyle_additions.csv` | November 30, 2026 | 8,984 | 33 |

The first extract contains baseline health, physical activity, and later chronic pain information.

The second extract contains additional lifestyle and occupational variables from the 2015–2016 survey round.

## Recreating the Data Extracts

The original NLSY97 reference numbers and their corresponding descriptive column names are documented in:

[src/dsm_project/data/nlsy97_columns.py](../src/dsm_project/data/nlsy97_columns.py)

Using the [NLS Investigator Tool](https://www.nlsinfo.org/investigator/pages/search?s=NLSY97):

1. Select the NLSY97 cohort.
2. Recreate the original extract using the reference numbers
   in `COLUMN_NAMES`.
3. Recreate the additional extract using the reference numbers
   in `LIFESTYLE_COLUMN_NAMES` and respondent ID `R0000100`.
4. Include all original cohort members in both extracts.
5. Export both datasets as CSV files with the original NLSY97
   reference numbers as column headers.

Create the local data directory:

```bash
mkdir -p data/local
```

Save the raw files in `data/local/` using the **exact filenames** specified above.

## Data Preparation

Run the following commands from the repository root:

```bash
uv run python scripts/rename_raw_nlsy97_columns.py
uv run python scripts/merge_nlsy97_datasets.py
```

The first script renames the original reference numbers into descriptive variable names without changing observation values.

The second script validates respondent identifiers, merges the two extracts, and renames the expanded dataset columns.

## Prepared Datasets

| Prepared Dataset | Rows | Columns | Used By |
|---|---:|---:|---|
| `nlsy97_renamed_physical_activity_chronic_pain.csv` | 8,984 | 23 | Notebook 01 |
| `nlsy97_renamed_lifestyle_additions.csv` | 8,984 | 55 | Notebooks 02 and 03 |

The expected directory structure is:

```text
data/
├── README.md
├── fixtures/
└── local/
    ├── nlsy97_raw_physical_activity_chronic_pain.csv
    ├── nlsy97_raw_lifestyle_additions.csv
    ├── nlsy97_renamed_physical_activity_chronic_pain.csv
    └── nlsy97_renamed_lifestyle_additions.csv
```

Notebook-specific filtering, missing-value handling, feature selection, and preprocessing are performed within each notebook.

## Dataset Documentation

See the dataset cards for provenance, variable definitions, units, checksums, sampling considerations, and limitations.

- [Original dataset card](../docs/DATASET_CARD.md)
- [Expanded dataset card](../docs/DATASET_CARD_EXPANDED.md)

## Privacy and Version Control

Respondent-level datasets are stored locally in `data/local/` and are excluded from Github.

Users should follow official NLS guidance regarding data access, citation, and redistribution.

## Synthetic Test Data

The `fixtures/` directory contains small synthetic datasets used to test data loading, validation, and integration.

Automated tests can run without real NLSY97 respondent data, but full notebook execution requires the prepared local datasets.