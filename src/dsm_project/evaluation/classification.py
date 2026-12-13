"""Evaluation metrics and threshold selection for binary classifiers"""

import numpy as np
from numpy.typing import ArrayLike
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)


def evaluate_classification(
    y_true: ArrayLike,
    y_pred: ArrayLike,
    scores: ArrayLike,
) -> dict[str, float | int]:
    """
    Calculate binary classification evaluation metrics

    Parameters
    ----------
    y_true : array-like
        Observed binary target values
    y_pred : array-like
        Predicted binary target values
    scores : array-like
        Predicted scores for the positive class

    Returns
    -------
    dict
        Classification metrics and error counts
    """
    tn, fp, fn, tp = confusion_matrix(
        y_true, y_pred, labels=[0, 1]
    ).ravel()

    return {
        "Balanced accuracy": float(
            balanced_accuracy_score(y_true, y_pred)
        ),
        "Pain recall": float(
            recall_score(y_true, y_pred, zero_division=0)
        ),
        "Specificity": float(tn / (tn + fp)) if tn + fp else np.nan,
        "Precision": float(
            precision_score(y_true, y_pred, zero_division=0)
        ),
        "F1": float(f1_score(y_true, y_pred, zero_division=0)),
        "Average precision": float(
            average_precision_score(y_true, scores)
        ),
        "False negatives": int(fn),
        "False positives": int(fp),
    }


def select_threshold(
    y_true: ArrayLike,
    scores: ArrayLike,
    thresholds: ArrayLike,
) -> float:
    """
    Select a threshold that maximizes balanced accuracy

    Parameters
    ----------
    y_true : array-like
        Observed binary target values
    scores : array-like
        Predicted positive-class scores
    thresholds : array-like
        Candidate classification thresholds

    Returns
    -------
    float
        Best threshold. Ties favor the first candidate.
    """
    scores = np.asarray(scores)
    thresholds = np.asarray(thresholds)

    if thresholds.size == 0:
        raise ValueError("At least one threshold is required.")

    threshold_scores = [
        balanced_accuracy_score(y_true, scores >= threshold)
        for threshold in thresholds
    ]

    return float(thresholds[np.argmax(threshold_scores)])