import numpy as np
import pytest

from dsm_project.evaluation import (
    evaluate_classification,
    paired_bootstrap_interval,
    select_threshold,
)


def test_classification_metrics():
    y_true = [0, 0, 1, 1]
    predictions = [0, 1, 1, 1]
    scores = [0.1, 0.6, 0.8, 0.9]

    metrics = evaluate_classification(
        y_true, predictions, scores
    )

    assert metrics["Balanced accuracy"] == pytest.approx(0.75)
    assert metrics["Pain recall"] == pytest.approx(1.0)
    assert metrics["Specificity"] == pytest.approx(0.5)
    assert metrics["False positives"] == 1
    assert metrics["False negatives"] == 0


def test_threshold_selection():
    y_true = [0, 0, 1, 1]
    scores = [0.1, 0.2, 0.4, 0.8]

    threshold = select_threshold(
        y_true, scores, [0.1, 0.3, 0.5]
    )

    assert threshold == pytest.approx(0.3)


def test_threshold_tie():
    threshold = select_threshold(
        [0, 1], [0.1, 0.9], [0.2, 0.5]
    )

    assert threshold == pytest.approx(0.2)


def test_bootstrap_identical_predictions():
    y_true = [0, 0, 1, 1]
    predictions = [0, 1, 1, 1]

    interval = paired_bootstrap_interval(
        y_true, predictions, predictions, n_resamples=100
    )

    np.testing.assert_allclose(interval, [0.0, 0.0])


def test_bootstrap_known_difference():
    interval = paired_bootstrap_interval(
        [0, 0, 1, 1],
        [0, 0, 0, 0],
        [0, 0, 1, 1],
        n_resamples=100,
    )

    np.testing.assert_allclose(interval, [0.5, 0.5])


def test_bootstrap_invalid_inputs():
    with pytest.raises(ValueError):
        paired_bootstrap_interval(
            [0, 0], [0, 0], [0, 0]
        )