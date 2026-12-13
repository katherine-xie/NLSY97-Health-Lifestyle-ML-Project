"""Evaluation helpers that preserve task-specific meaning."""

from dsm_project.evaluation.classification import (
    evaluate_classification,
    select_threshold,
)
from dsm_project.evaluation.comparison import comparison_table
from dsm_project.evaluation.regression import evaluate_regression
from dsm_project.evaluation.uncertainty import paired_bootstrap_interval

__all__ = [
    "comparison_table",
    "evaluate_classification",
    "evaluate_regression",
    "paired_bootstrap_interval",
    "select_threshold",
]