# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Demonstrate why KNN requires careful scaling
# Concepts: distance, StandardScaler, nearest neighbours, k
# Teaching task: Compare k=1, 3 and 5.
# Important note: A large-scale irrelevant feature can dominate distance.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 3: show why distance-based KNN needs scaling."""

import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Features are [distance_metres, preference_score_0_to_1].
x_train = np.array(
    [
        [100, 0.10], [150, 0.20], [200, 0.15],
        [800, 0.75], [850, 0.85], [900, 0.80],
        [400, 0.70], [450, 0.65],
    ]
)
y_train = np.array(["walk", "walk", "walk", "bus", "bus", "bus", "cycle", "cycle"])
query = np.array([[500, 0.78]])

unscaled = KNeighborsClassifier(n_neighbors=3)
unscaled.fit(x_train, y_train)

scaled = Pipeline(
    [
        ("scale", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=3)),
    ]
)
scaled.fit(x_train, y_train)

print("Query:", query.tolist()[0])
print("Prediction without scaling:", unscaled.predict(query)[0])
print("Prediction with scaling:", scaled.predict(query)[0])

distances, indices = scaled.named_steps["knn"].kneighbors(
    scaled.named_steps["scale"].transform(query)
)
print("Scaled neighbour labels:", y_train[indices[0]].tolist())
print("Scaled distances:", np.round(distances[0], 3).tolist())
