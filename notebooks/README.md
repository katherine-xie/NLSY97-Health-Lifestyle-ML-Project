# Applied Machine Learning Notebooks

This directory contains three investigations using National Longitudinal Survey of Youth 1997 (NLSY97) data.

## Notebooks

| Notebook | Scientific Focus | Algorithms |
|---|---|---|
| [01 — Physical Activity and Chronic Pain](01-physical-activity-chronic-pain-logistic-regression.ipynb) | Predicting later chronic pain | Logistic regression, KNN, decision tree classifier, random forest, MLP, AdaBoost |
| [02 — Occupational and Lifestyle Patterns](02-occupational-lifestyle-clustering.ipynb) | Exploring lifestyle patterns across occupational groups | PCA, K-means, DBSCAN |
| [03 — Lifestyle and Sleep Duration](03-lifestyle-sleep-duration-regression.ipynb) | Predicting reported sleep duration | Linear regression, decision tree regressor |

## Notebook Organization

Each notebook presents:

- A scientific question and dataset description
- Exploratory data analysis
- Mathematical foundations of the algorithms
- Data preparation and experimental boundaries
- Model evaluation and interpretation
- Assumptions, limitations, and conclusions

All algorithms are imported from the project package rather than implemented directly within the notebooks.

## Execution

Follow the environment setup instructions in the [root README](../README.md) and prepare the datasets using the [data instructions](../data/README.md).

Select the project Python environment, restart the notebook kernel, and execute all cells in order.

The notebooks can be executed independently.