# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Create complementary exploratory plots
# Concepts: histogram, box plot, scatter plot, group comparison
# Teaching task: Add one observation and identify which panels change.
# Important note: Visible association is evidence to investigate, not a causal conclusion.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: complementary exploratory plots."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

input_path = Path(__file__).with_name("learner_data.csv")
data = pd.read_csv(input_path)

# Clean only what is required for these plots and report the effect.
data["group"] = data["group"].str.strip().str.upper()
data["score"] = pd.to_numeric(data["score"], errors="coerce")
plot_data = data.drop_duplicates().dropna(subset=["score", "study_hours"])
print("Rows available for plotting:", len(plot_data))

sns.set_theme(style="whitegrid")
figure, axes = plt.subplots(1, 3, figsize=(12, 3.8))

sns.histplot(data=plot_data, x="score", bins=5, ax=axes[0], color="#4D2AA5")
axes[0].set_title("Score distribution")

sns.boxplot(data=plot_data, x="group", y="score", ax=axes[1], color="#DFF5F1")
axes[1].set_title("Scores by group")

sns.scatterplot(
    data=plot_data,
    x="study_hours",
    y="score",
    hue="group",
    ax=axes[2],
)
axes[2].set_title("Study hours and score")

figure.tight_layout()
output_path = Path(__file__).with_name("exploratory_plots.png")
figure.savefig(output_path, dpi=150)
print("Saved:", output_path.name)
