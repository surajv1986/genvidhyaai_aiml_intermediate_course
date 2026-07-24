# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare array shapes and vectorised standardisation
# Concepts: NumPy array, axis, broadcasting, shape
# Teaching task: Add a feature column and predict the new shapes.
# Important note: Broadcasting can produce a result even when the intended alignment is wrong.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: array shapes, axes and vectorised operations."""

import numpy as np

# Rows are learners; columns are [study_hours, attendance_percent, score].
data = np.array(
    [
        [2.0, 72.0, 58.0],
        [4.0, 80.0, 68.0],
        [6.0, 90.0, 82.0],
        [8.0, 96.0, 91.0],
    ]
)

# keepdims=True keeps a 1x3 row so broadcasting is easy to inspect.
column_means = data.mean(axis=0, keepdims=True)
column_standard_deviations = data.std(axis=0, keepdims=True)
standardised = (data - column_means) / column_standard_deviations

print("Data shape:", data.shape)
print("Mean shape:", column_means.shape)
print("Standardised shape:", standardised.shape)
print("Standardised values:\n", np.round(standardised, 3))
