# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Visualise a distribution and compare bin choices
# Concepts: histogram, bins, skew, median, saved chart
# Teaching task: Change the number of bins and add one long commute time.
# Important note: Bins change appearance; the underlying observations do not change.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: inspect a distribution through a histogram."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Commute times are intentionally right-skewed: most journeys are short,
# while a small number take much longer.
commute_minutes = np.array(
    [12, 14, 15, 16, 17, 18, 18, 19, 20, 21, 22, 24, 25, 27, 31, 42, 55]
)

print("Count:", len(commute_minutes))
print("Mean:", round(float(commute_minutes.mean()), 2))
print("Median:", round(float(np.median(commute_minutes)), 2))

# Try 4, 6 and 10 bins. The visual grouping changes, but the data does not.
bin_count = 6
plt.hist(commute_minutes, bins=bin_count, color="#4D2AA5", edgecolor="white")
plt.axvline(commute_minutes.mean(), color="#B43A53", label="Mean")
plt.axvline(np.median(commute_minutes), color="#2A8B70", label="Median")
plt.title("Distribution of commute times")
plt.xlabel("Minutes")
plt.ylabel("Number of journeys")
plt.legend()
plt.tight_layout()

output_path = Path(__file__).with_name("commute_histogram.png")
plt.savefig(output_path, dpi=150)
print("Saved:", output_path.name)
