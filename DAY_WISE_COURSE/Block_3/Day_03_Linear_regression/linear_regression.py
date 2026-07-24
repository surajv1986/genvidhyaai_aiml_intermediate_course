# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Fit linear regression and inspect residuals
# Concepts: coefficient, intercept, prediction, residual, R-squared
# Teaching task: Add an extreme example and compare coefficient and residuals.
# Important note: A coefficient expresses model association, not automatic causation.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: fit a line and inspect residual errors."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

study_hours = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=float).reshape(-1, 1)
scores = np.array([50, 57, 63, 69, 76, 80, 87, 91], dtype=float)

model = LinearRegression()
model.fit(study_hours, scores)
predictions = model.predict(study_hours)
residuals = scores - predictions

print("Intercept:", round(float(model.intercept_), 3))
print("Coefficient:", round(float(model.coef_[0]), 3))
print("Mean absolute error:", round(mean_absolute_error(scores, predictions), 3))
print("R-squared:", round(r2_score(scores, predictions), 3))
print("Residuals:", np.round(residuals, 2).tolist())

figure, axes = plt.subplots(1, 2, figsize=(9, 3.8))
axes[0].scatter(study_hours[:, 0], scores, label="Observed", color="#4D2AA5")
axes[0].plot(study_hours[:, 0], predictions, label="Fitted line", color="#B43A53")
axes[0].set(xlabel="Study hours", ylabel="Score", title="Linear regression")
axes[0].legend()
axes[1].axhline(0, color="black", linewidth=1)
axes[1].scatter(predictions, residuals, color="#2A8B70")
axes[1].set(xlabel="Predicted score", ylabel="Residual", title="Residual plot")
figure.tight_layout()

output_path = Path(__file__).with_name("linear_regression_diagnostics.png")
figure.savefig(output_path, dpi=150)
print("Saved:", output_path.name)
