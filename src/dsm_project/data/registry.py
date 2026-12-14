"""Resolve the configured dataset adapter"""

from dsm_project.config import ProjectConfig
from dsm_project.contracts import ProjectDataset
from dsm_project.data.csv_adapter import CSVProjectAdapter


def load_project_dataset(config: ProjectConfig) -> ProjectDataset:
    """Load and validate the configured CSV dataset"""

    adapter_name = str(config.dataset["adapter"])

    if adapter_name != "csv":
        raise ValueError(f"Unknown dataset adapter: {adapter_name}")

    return CSVProjectAdapter().load(config)