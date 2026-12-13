"""Validate the three NLSY97 notebooks"""

import ast
import os
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

ROOT = Path(__file__).parents[1]
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


@pytest.mark.parametrize("number", ("01", "02", "03"))
def test_required_notebooks_exist(number: str) -> None:
    assert len(list((ROOT / "notebooks").glob(f"{number}-*.ipynb"))) == 1


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.name)
def test_notebook_structure(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)

    markdown = [c.source for c in notebook.cells if c.cell_type == "markdown"]
    code = [c.source for c in notebook.cells if c.cell_type == "code"]
    text = "\n".join(markdown)
    source = "\n".join(code)

    assert markdown[0].startswith("# ")
    assert len(code) >= 2
    assert notebook.metadata.kernelspec.name == "dsm-project"
    assert "STUDENT WORK" not in text + source
    assert "configs/example.toml" not in source
    assert "create_student_algorithm" in source

    for number in range(1, 10):
        assert f"## {number}." in text

    for cell in code:
        ast.parse(cell)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.name)
def test_math_delimiters(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)

    for cell in notebook.cells:
        if cell.cell_type == "markdown":
            lines = [line.strip() for line in cell.source.splitlines()]
            assert "[" not in lines
            assert "]" not in lines
            assert cell.source.count("$$") % 2 == 0


def test_required_algorithms_are_covered() -> None:
    expected = {
        "01": (
            "batch_logistic_regression",
            "knn_classifier",
            "decision_tree_classifier",
            "random_forest_classifier",
            "mlp_classifier",
            "adaboost_classifier",
        ),
        "02": ("pca", "kmeans", "dbscan"),
        "03": ("linear_regression", "decision_tree_regressor"),
    }

    for number, algorithms in expected.items():
        path = next((ROOT / "notebooks").glob(f"{number}-*.ipynb"))
        notebook = nbformat.read(path, as_version=4)
        source = "\n".join(
            cell.source for cell in notebook.cells if cell.cell_type == "code"
        )
        strings = {
            node.value
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
        }

        for algorithm in algorithms:
            assert algorithm in strings, f"{path.name}: {algorithm}"


@pytest.mark.skipif(
    os.getenv("RUN_PROJECT_NOTEBOOKS") != "1",
    reason="Full execution requires prepared local NLSY97 data.",
)
@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.name)
def test_notebook_execution(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=600,
        kernel_name="dsm-project",
        resources={"metadata": {"path": str(ROOT)}},
    )
    client.execute()