# Synthetic Test Fixtures

This directory contains small, artificial datasets used to verify the NLSY97 data processing pipeline.

These files do not contain real NLSY97 respondent records.

## Fixtures

| File | Dimensions | Purpose |
|---|---|---|
| `nlsy97_synthetic_fixture.csv` | 10 rows × 23 columns | Represents the original physical activity and chronic pain dataset |
| `nlsy97_synthetic_lifestyle_additions.csv` | 10 rows × 33 columns | Represents the additional lifestyle and occupation dataset |

## Testing

The fixtures support tests for:

- Dataset structure and expected columns
- CSV adapter compatibility
- Respondent identifier validation
- Correct alignment of merged observations
- Preservation of original values
- Rejection of duplicate or mismatched respondent identifiers

The corresponding tests are located in [tests/test_nlsy97_data.py](../../tests/test_nlsy97_data.py).

Run the data integration tests with:

```bash
uv run pytest -q tests/test_nlsy97_data.py
```

These fixtures verify data processing behavior. They are not intended for scientific analysis or model performance evaluation.