# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Inspect K-means assignments and inertia
# Concepts: centroid, assignment, update, inertia, value of k
# Teaching task: Compare k=2 and k=3 and interpret cautiously.
# Important note: Cluster numbers have no inherent meaning or value.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: compare K-means assignments for two values of k."""

import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Features are [weekly_practice_hours, collaboration_score].
profiles = np.array(
    [
        [1, 2], [2, 2], [2, 3], [3, 2],
        [6, 6], [7, 6], [6, 7], [7, 7],
        [3, 7], [4, 8], [3, 8],
    ],
    dtype=float,
)

scaled_profiles = StandardScaler().fit_transform(profiles)

for k in [2, 3]:
    model = KMeans(n_clusters=k, n_init=20, random_state=5)
    labels = model.fit_predict(scaled_profiles)
    print(f"\nk = {k}")
    print("Inertia:", round(float(model.inertia_), 3))
    print("Assignments:", labels.tolist())
    print("Centres in scaled space:\n", np.round(model.cluster_centers_, 3))
