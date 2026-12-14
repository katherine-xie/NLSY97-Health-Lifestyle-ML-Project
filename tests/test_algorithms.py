"""Tests for the student algorithm registry"""

import pytest

from dsm_project.algorithms import (
    create_student_algorithm,
    registered_student_algorithms,
)
from dsm_project.algorithms.student.linear_regression import LinearRegression


def test_student_registry_exposes_all_implementations() -> None:
    assert registered_student_algorithms() == (
        "adaboost_classifier",
        "batch_logistic_regression",
        "dbscan",
        "decision_tree_classifier",
        "decision_tree_regressor",
        "kmeans",
        "knn_classifier",
        "linear_regression",
        "mlp_classifier",
        "pca",
        "random_forest_classifier",
    )


def test_registry_creates_student_algorithm() -> None:
    estimator = create_student_algorithm("linear_regression")
    assert isinstance(estimator, LinearRegression)


def test_registry_rejects_unknown_algorithm() -> None:
    with pytest.raises(ValueError, match="Unknown student algorithm"):
        create_student_algorithm("unknown_algorithm")