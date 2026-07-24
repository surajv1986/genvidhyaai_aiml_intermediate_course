# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Show how an outlier changes covariance and correlation
# Concepts: covariance, Pearson correlation, scatter plot, outlier sensitivity
# Teaching task: Move the outlier and record the new correlation.
# Important note: A changed correlation still does not establish causation.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: measure an outlier's effect on correlation."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

hours = np.array([1, 2, 3, 4, 5, 6], dtype=float)
scores = np.array([52, 60, 66, 75, 82, 88], dtype=float)


def report(label: str, x: np.ndarray, y: np.ndarray) -> None:
    """Print covariance and Pearson correlation for a paired dataset."""

    covariance = np.cov(x, y, ddof=0)[0, 1]
    correlation = np.corrcoef(x, y)[0, 1]
    print(label, "covariance =", round(float(covariance), 3))
    print(label, "correlation =", round(float(correlation), 3))


report("Original", hours, scores)

# Add an unusual case: many study hours but a low score.
hours_with_outlier = np.append(hours, 8)
scores_with_outlier = np.append(scores, 45)
report("With outlier", hours_with_outlier, scores_with_outlier)

plt.scatter(hours, scores, label="Original", color="#4D2AA5")
plt.scatter([8], [45], label="Added outlier", color="#B43A53", s=90)
plt.xlabel("Study hours")
plt.ylabel("Quiz score")
plt.title("Correlation is sensitive to unusual observations")
plt.legend()
plt.tight_layout()
output_path = Path(__file__).with_name("correlation_outlier.png")
plt.savefig(output_path, dpi=150)
print("Saved:", output_path.name)
