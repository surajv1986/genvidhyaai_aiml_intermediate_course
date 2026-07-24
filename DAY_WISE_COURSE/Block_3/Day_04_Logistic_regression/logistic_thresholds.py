# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare classification errors at different thresholds
# Concepts: probability, threshold, confusion matrix, precision, recall
# Teaching task: Evaluate a third threshold and explain its trade-off.
# Important note: Threshold choice should reflect real error costs.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: compare error trade-offs at two thresholds."""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score

# Feature: a continuous readiness score. Target: later successful completion.
x = np.array([0.10, 0.15, 0.22, 0.30, 0.35, 0.42, 0.48, 0.55,
              0.60, 0.68, 0.72, 0.78, 0.84, 0.90]).reshape(-1, 1)
y = np.array([0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1])

model = LogisticRegression()
model.fit(x, y)
probabilities = model.predict_proba(x)[:, 1]

for threshold in [0.40, 0.70]:
    predictions = (probabilities >= threshold).astype(int)
    matrix = confusion_matrix(y, predictions)
    print(f"\nThreshold {threshold:.2f}")
    print("Confusion matrix:\n", matrix)
    print("Precision:", round(precision_score(y, predictions, zero_division=0), 3))
    print("Recall:", round(recall_score(y, predictions, zero_division=0), 3))
