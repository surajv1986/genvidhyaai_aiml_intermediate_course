# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare models with repeated cross-validation
# Concepts: cross-validation, precision, recall, scoring, model selection
# Teaching task: Change the scoring metric and explain whether the preferred model changes.
# Important note: Select before using the final test set.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: compare models through repeated cross-validation."""

import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

features, target = make_classification(
    n_samples=180,
    n_features=6,
    n_informative=4,
    n_redundant=0,
    weights=[0.68, 0.32],
    class_sep=0.9,
    random_state=21,
)

models = {
    "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
    "tree": DecisionTreeClassifier(max_depth=4, random_state=21),
}
cross_validation = StratifiedKFold(n_splits=5, shuffle=True, random_state=21)

for name, model in models.items():
    scores = cross_validate(
        model,
        features,
        target,
        cv=cross_validation,
        scoring=["accuracy", "precision", "recall"],
    )
    print("\nModel:", name)
    for metric in ["accuracy", "precision", "recall"]:
        values = scores["test_" + metric]
        print(metric, "mean =", round(float(np.mean(values)), 3),
              "folds =", np.round(values, 3).tolist())
