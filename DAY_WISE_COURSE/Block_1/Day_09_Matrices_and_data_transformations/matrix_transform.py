# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Centre and scale a feature matrix
# Concepts: matrix shape, column mean, standard deviation, vectorised transform
# Teaching task: Verify one transformed row by hand.
# Important note: The fitted transformation parameters must later come from training data only.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: centre and scale a feature matrix."""

import numpy as np

# Rows are journeys; columns are [distance_km, duration_minutes].
journeys = np.array(
    [
        [2.0, 12.0],
        [5.0, 24.0],
        [8.0, 36.0],
        [11.0, 45.0],
    ]
)

# axis=0 calculates one statistic per feature column.
column_means = journeys.mean(axis=0)
column_standard_deviations = journeys.std(axis=0)

standardised = (journeys - column_means) / column_standard_deviations

print("Original shape:", journeys.shape)
print("Column means:", np.round(column_means, 3))
print("Column standard deviations:", np.round(column_standard_deviations, 3))
print("Standardised matrix:\n", np.round(standardised, 3))
print("Check transformed means:", np.round(standardised.mean(axis=0), 6))
