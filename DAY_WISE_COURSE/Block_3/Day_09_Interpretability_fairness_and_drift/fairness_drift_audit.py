# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Audit group recall and simple feature drift
# Concepts: group metric, representation, distribution shift, monitoring trigger
# Teaching task: Change one group prediction and recompute the gap.
# Important note: Fairness cannot be reduced to a single metric.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: audit group recall and simple feature drift."""

from collections import defaultdict

import numpy as np

records = [
    {"group": "A", "truth": 1, "prediction": 1},
    {"group": "A", "truth": 1, "prediction": 1},
    {"group": "A", "truth": 1, "prediction": 0},
    {"group": "A", "truth": 0, "prediction": 0},
    {"group": "B", "truth": 1, "prediction": 0},
    {"group": "B", "truth": 1, "prediction": 0},
    {"group": "B", "truth": 1, "prediction": 1},
    {"group": "B", "truth": 0, "prediction": 0},
]

group_counts: dict[str, dict[str, int]] = defaultdict(lambda: {"tp": 0, "fn": 0})
for record in records:
    if record["truth"] == 1 and record["prediction"] == 1:
        group_counts[record["group"]]["tp"] += 1
    elif record["truth"] == 1 and record["prediction"] == 0:
        group_counts[record["group"]]["fn"] += 1

for group, counts in sorted(group_counts.items()):
    recall = counts["tp"] / (counts["tp"] + counts["fn"])
    print(group, "recall =", round(recall, 3), counts)

# Compare one feature between training and a new production batch.
training_hours = np.array([2, 3, 4, 4, 5, 6, 7, 8], dtype=float)
new_batch_hours = np.array([5, 6, 7, 8, 8, 9, 10, 10], dtype=float)
mean_shift = new_batch_hours.mean() - training_hours.mean()
pooled_standard_deviation = training_hours.std()

print("Training mean:", round(float(training_hours.mean()), 3))
print("New-batch mean:", round(float(new_batch_hours.mean()), 3))
print("Mean shift in training standard deviations:",
      round(float(mean_shift / pooled_standard_deviation), 3))
