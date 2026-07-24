# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare document vectors with cosine similarity
# Concepts: dot product, vector norm, cosine, magnitude
# Teaching task: Scale one vector and explain why cosine remains unchanged.
# Important note: Similarity depends on the chosen features and vocabulary.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: compare document vectors by angle."""

import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """Return cosine similarity, rejecting zero-length vectors."""

    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        raise ValueError("Cosine similarity is undefined for a zero vector.")
    return float(np.dot(a, b) / denominator)


# Feature order: [python, data, art].
document_a = np.array([4.0, 3.0, 0.0])
document_b = np.array([8.0, 6.0, 0.0])  # Same direction, larger magnitude.
document_c = np.array([0.0, 1.0, 5.0])

for name, vector in {"B": document_b, "C": document_c}.items():
    print("Dot product A·" + name + ":", float(np.dot(document_a, vector)))
    print("Cosine A↔" + name + ":", round(cosine_similarity(document_a, vector), 3))
