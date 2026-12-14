# Machine Learning Implementations

This directory contains the 11 machine learning algorithms implemented for the NLSY97 Health and Lifestyle ML Project.

## Supervised Classification

| Algorithm | Module |
|---|---|
| Logistic regression | `logistic_regression.py` |
| K-nearest neighbors | `knn_classifier.py` |
| Decision tree classifier | `decision_tree_classifier.py` |
| Random forest | `random_forest_classifier.py` |
| Multilayer perceptron | `mlp_classifier.py` |
| AdaBoost | `adaboost_classifier.py` |

## Supervised Regression

| Algorithm | Module |
|---|---|
| Linear regression | `linear_regression.py` |
| Decision tree regressor | `decision_tree_regressor.py` |

## Unsupervised Learning

| Algorithm | Module |
|---|---|
| Principal component analysis | `pca.py` |
| K-means clustering | `kmeans.py` |
| DBSCAN | `dbscan.py` |

## Implementation and Testing

The core mathematics of each algorithm is implemented using NumPy.

All algorithms are registered in `../registry.py` and used in the applied case-study notebooks.

Corresponding unit tests are located in `tests/` and evaluate correctness, input validation, output contracts, and reproducibility where applicable.