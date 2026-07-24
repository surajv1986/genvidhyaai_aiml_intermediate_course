# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare shallow and deep decision trees
# Concepts: split, impurity, depth, training accuracy, test accuracy
# Teaching task: Change max_depth and print the new rules.
# Important note: A deeper tree can memorise small training datasets.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: compare shallow and deep decision trees."""

import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

random_generator = np.random.default_rng(12)
study_hours = random_generator.uniform(0, 10, 80)
attendance = random_generator.uniform(55, 100, 80)

# Create a learnable rule plus a little label noise.
target = ((study_hours > 4.5) & (attendance > 72)).astype(int)
noise_indices = random_generator.choice(len(target), size=8, replace=False)
target[noise_indices] = 1 - target[noise_indices]

features = np.column_stack([study_hours, attendance])
x_train, x_test, y_train, y_test = train_test_split(
    features, target, test_size=0.30, random_state=4, stratify=target
)

for depth in [2, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=4)
    tree.fit(x_train, y_train)
    train_accuracy = accuracy_score(y_train, tree.predict(x_train))
    test_accuracy = accuracy_score(y_test, tree.predict(x_test))
    print("\nDepth:", depth)
    print("Training accuracy:", round(train_accuracy, 3))
    print("Test accuracy:", round(test_accuracy, 3))
    print(export_text(tree, feature_names=["study_hours", "attendance"], max_depth=3))
