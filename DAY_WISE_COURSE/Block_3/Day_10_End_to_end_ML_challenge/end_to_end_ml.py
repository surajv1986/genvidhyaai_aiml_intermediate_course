# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Run a reproducible two-model ML comparison
# Concepts: pipeline, baseline, cross-validation, held-out test, model card
# Teaching task: Complete the model-card template from the printed evidence.
# Important note: A classroom result is not evidence for real deployment.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: reproducible model comparison and final test."""

import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

features, target = make_classification(
    n_samples=240,
    n_features=8,
    n_informative=5,
    n_redundant=1,
    weights=[0.65, 0.35],
    class_sep=1.0,
    random_state=30,
)
x_development, x_test, y_development, y_test = train_test_split(
    features,
    target,
    test_size=0.25,
    random_state=30,
    stratify=target,
)

candidate_models = {
    "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
    "tree": DecisionTreeClassifier(max_depth=4, random_state=30),
}

validation_scores: dict[str, float] = {}
for name, model in candidate_models.items():
    scores = cross_val_score(
        model,
        x_development,
        y_development,
        cv=5,
        scoring="balanced_accuracy",
    )
    validation_scores[name] = float(scores.mean())
    print(name, "CV balanced accuracy:", round(validation_scores[name], 3))

selected_name = max(validation_scores, key=validation_scores.get)
selected_model = candidate_models[selected_name]
selected_model.fit(x_development, y_development)
test_predictions = selected_model.predict(x_test)

print("\nSelected model:", selected_name)
print("Final held-out test report:")
print(classification_report(y_test, test_predictions, digits=3, zero_division=0))
print("Use these results to complete model_card_template.txt.")
