# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Calculate standard deviation and compare z-scores
# Concepts: mean, population standard deviation, z-score, units
# Teaching task: Add one new value and explain how every z-score changes.
# Important note: A z-score describes position within one distribution, not raw performance.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: compare positions using z-scores."""

from statistics import fmean, pstdev


def z_score(value: float, group: list[float]) -> float:
    """Return how many population standard deviations value is from the mean."""

    mean = fmean(group)
    standard_deviation = pstdev(group)
    if standard_deviation == 0:
        raise ValueError("A z-score is undefined when every value is identical.")
    return (value - mean) / standard_deviation


quiz_scores = [52, 60, 64, 70, 74, 78, 82, 90]
run_times = [18.4, 17.8, 17.2, 16.9, 16.5, 16.1, 15.8, 15.2]

quiz_value = 90
run_value = 15.2

print("Quiz z-score:", round(z_score(quiz_value, quiz_scores), 3))
print("Run-time z-score:", round(z_score(run_value, run_times), 3))
print("Remember: lower running time is better, so interpretation needs context.")
