"""Verify the structure of the final project repository"""

from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_required_project_files_exist() -> None:
    required = (
        "README.md",
        "LICENSE",
        "pyproject.toml",
        "uv.lock",
        ".gitignore",
        ".python-version",
        "data/README.md",
        "docs/DATASET_CARD.md",
        "docs/DATASET_CARD_EXPANDED.md",
        "docs/COURSE_PACKAGE_PROVENANCE.md",
        "configs/chronic_pain.toml",
        "configs/occupational_lifestyle.toml",
        "configs/sleep_duration.toml",
        "notebooks/README.md",
        "scripts/setup_project.py",
        "scripts/merge_nlsy97_datasets.py",
        "scripts/rename_raw_nlsy97_columns.py",
        "src/dsm_project/algorithms/student/README.md",
        ".github/workflows/quality.yml",
        ".github/pull_request_template.md",
    )

    for relative_path in required:
        assert (ROOT / relative_path).is_file(), relative_path


def test_sensitive_and_generated_paths_are_ignored() -> None:
    ignore = (ROOT / ".gitignore").read_text().splitlines()

    for pattern in (
        ".env",
        ".venv/",
        "data/local/*",
        "artifacts/*",
        "__pycache__/",
        ".ipynb_checkpoints/",
    ):
        assert pattern in ignore