# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Clean a labelled table with an auditable sequence
# Concepts: DataFrame, missing values, type conversion, duplicates, normalisation
# Teaching task: Change the missing-value policy and compare retained rows.
# Important note: Dropping or filling data is an analytical decision, not housekeeping.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: an auditable DataFrame cleaning sequence."""

from pathlib import Path

import pandas as pd

input_path = Path(__file__).with_name("learner_data.csv")
data = pd.read_csv(input_path)

print("Raw rows:", len(data))
print("Missing values before cleaning:\n", data.isna().sum())

# Standardise group labels before checking duplicates.
data["group"] = data["group"].str.strip().str.upper()

# Invalid numeric text becomes NaN rather than crashing the pipeline.
data["score"] = pd.to_numeric(data["score"], errors="coerce")

data = data.drop_duplicates()
print("Rows after removing duplicates:", len(data))

# This classroom policy retains only rows with a usable score.
clean = data.dropna(subset=["score"]).copy()
clean["score"] = clean["score"].astype(float)

output_path = Path(__file__).with_name("learner_data_clean.csv")
clean.to_csv(output_path, index=False)

print("Clean rows:", len(clean))
print("Group means:\n", clean.groupby("group")["score"].mean().round(2))
print("Saved:", output_path.name)
