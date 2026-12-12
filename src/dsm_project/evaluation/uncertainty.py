"""Bootstrap uncertainty estimates for model comparisons"""

import numpy as np
from numpy.typing import ArrayLike, NDArray
from sklearn.metrics import balanced_accuracy_score


def paired_bootstrap_interval(
    y_true: ArrayLike,
    prediction_a: ArrayLike,
    prediction_b: ArrayLike,
    n_resamples: int = 1000,
    random_state: int = 438,
) -> NDArray[np.float64]:
    """
    Estimate a paired, class-stratified bootstrap interval

    Parameters
    ----------
    y_true : array-like
        Observed binary target values.
    prediction_a : array-like
        Predictions from the first model.
    prediction_b : array-like
        Predictions from the second model.
    n_resamples : int
        Number of bootstrap repetitions.
    random_state : int
        Random seed for reproducibility.

    Returns
    -------
    ndarray
        Lower and upper bounds of the approximate 95% interval
        for the balanced accuracy difference (B minus A).
    """
    y_true = np.asarray(y_true)
    prediction_a = np.asarray(prediction_a)
    prediction_b = np.asarray(prediction_b)

    if y_true.ndim != 1:
        raise ValueError("Targets must be one-dimensional.")

    if not y_true.shape == prediction_a.shape == prediction_b.shape:
        raise ValueError("Targets and predictions must have matching shapes.")

    if n_resamples <= 0:
        raise ValueError("Number of resamples must be positive.")

    if not all(
        np.isin(values, [0, 1]).all()
        for values in (y_true, prediction_a, prediction_b)
    ):
        raise ValueError("Targets and predictions must be binary.")

    rng = np.random.default_rng(random_state)

    indices_zero = np.flatnonzero(y_true == 0)
    indices_one = np.flatnonzero(y_true == 1)

    if not len(indices_zero) or not len(indices_one):
        raise ValueError("Both outcome classes are required.")

    differences = np.empty(n_resamples)

    for i in range(n_resamples):
        # Preserve class proportions and pair the model predictions
        indices = np.concatenate([
            rng.choice(indices_zero, size=len(indices_zero), replace=True),
            rng.choice(indices_one, size=len(indices_one), replace=True),
        ])

        differences[i] = (
            balanced_accuracy_score(
                y_true[indices], prediction_b[indices]
            )
            - balanced_accuracy_score(
                y_true[indices], prediction_a[indices]
            )
        )

    return np.percentile(differences, [2.5, 97.5])