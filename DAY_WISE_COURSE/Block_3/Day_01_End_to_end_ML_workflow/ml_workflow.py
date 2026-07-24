# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Map a baseline model to the train/test workflow
# Concepts: features, target, split, baseline, test metric
# Teaching task: Change the split seed and compare the test result.
# Important note: The small synthetic data is for workflow teaching, not performance claims.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: trace an end-to-end baseline ML workflow."""

import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Features are [study_hours, attendance_percent].
features = np.array(
    [
        [1, 60], [2, 65], [2, 72], [3, 75], [3, 80], [4, 82],
        [4, 88], [5, 85], [5, 90], [6, 92], [7, 94], [8, 96],
    ]
)
target = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1])

# The held-out test examples do not participate in fitting.
x_train, x_test, y_train, y_test = train_test_split(
    features,
    target,
    test_size=0.33,
    random_state=7,
    stratify=target,
)

# A baseline predicts the most frequent training class.
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(x_train, y_train)
predictions = baseline.predict(x_test)

print("Training examples:", len(x_train))
print("Test examples:", len(x_test))
print("Baseline predictions:", predictions.tolist())
print("Baseline test accuracy:", round(accuracy_score(y_test, predictions), 3))
