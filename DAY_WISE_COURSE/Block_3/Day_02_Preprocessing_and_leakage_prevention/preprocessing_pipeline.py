# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Prevent leakage through a fitted preprocessing pipeline
# Concepts: ColumnTransformer, imputation, one-hot encoding, scaling
# Teaching task: Add one missing numeric value and inspect the transformed shape.
# Important note: Fit preprocessing only through the training pipeline.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: fit preprocessing only through a training pipeline."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

data = pd.DataFrame(
    {
        "hours": [1, 2, None, 3, 4, 5, 6, 7, 8, 5, 2, 7],
        "attendance": [60, 70, 68, 75, 80, 82, 92, 95, 96, 88, 65, 91],
        "study_group": ["solo", "solo", "group", "solo", "group", "group",
                        "group", "solo", "group", "solo", "group", "solo"],
        "ready": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1],
    }
)

x = data.drop(columns="ready")
y = data["ready"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=11, stratify=y
)

numeric_features = ["hours", "attendance"]
categorical_features = ["study_group"]

numeric_pipeline = Pipeline(
    [
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ]
)
categorical_pipeline = Pipeline(
    [
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("encode", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocess = ColumnTransformer(
    [
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ]
)

model = Pipeline(
    [
        ("preprocess", preprocess),
        ("classifier", LogisticRegression(max_iter=500)),
    ]
)
model.fit(x_train, y_train)

transformed_test = model.named_steps["preprocess"].transform(x_test)
print("Raw test shape:", x_test.shape)
print("Transformed test shape:", transformed_test.shape)
print("Test accuracy:", round(model.score(x_test, y_test), 3))
