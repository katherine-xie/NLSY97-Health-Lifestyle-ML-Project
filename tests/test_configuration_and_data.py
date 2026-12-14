"""Verify project configurations and CSV data validation"""

from dataclasses import replace
from pathlib import Path

import pandas as pd
import pytest

from dsm_project.config import load_config
from dsm_project.contracts import TaskKind
from dsm_project.data import load_project_dataset

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data/fixtures"


@pytest.fixture
def synthetic_csv(tmp_path: Path) -> Path:
    original = pd.read_csv(FIXTURES / "nlsy97_synthetic_fixture.csv")
    additions = pd.read_csv(FIXTURES / "nlsy97_synthetic_lifestyle_additions.csv")
    data = original.merge(additions, on="respondent_id", validate="one_to_one")

    path = tmp_path / "synthetic.csv"
    data.to_csv(path, index=False)

    return path


@pytest.mark.parametrize(
    ("filename", "task"),
    [
        ("chronic_pain.toml", TaskKind.CLASSIFICATION),
        ("occupational_lifestyle.toml", TaskKind.UNSUPERVISED),
        ("sleep_duration.toml", TaskKind.REGRESSION),
    ],
)
def test_project_configurations(filename, task, synthetic_csv):
    config = load_config(ROOT / "configs" / filename)
    config = replace(
        config, dataset={**config.dataset, "path": str(synthetic_csv)}
    )

    dataset = load_project_dataset(config)

    assert len(dataset.observations) == 10
    assert dataset.observations[dataset.identifier].is_unique
    assert dataset.tasks[task.value].kind is task


def test_missing_csv(tmp_path: Path):
    config = load_config(ROOT / "configs/chronic_pain.toml")
    config = replace(
        config, dataset={**config.dataset, "path": str(tmp_path / "missing.csv")}
    )

    with pytest.raises(FileNotFoundError, match="Student data not found"):
        load_project_dataset(config)


def test_duplicate_identifiers(synthetic_csv: Path):
    config = load_config(ROOT / "configs/chronic_pain.toml")

    data = pd.read_csv(synthetic_csv)
    data.loc[1, "respondent_id"] = data.loc[0, "respondent_id"]
    data.to_csv(synthetic_csv, index=False)

    config = replace(
        config, dataset={**config.dataset, "path": str(synthetic_csv)}
    )

    with pytest.raises(ValueError, match="must be unique"):
        load_project_dataset(config)