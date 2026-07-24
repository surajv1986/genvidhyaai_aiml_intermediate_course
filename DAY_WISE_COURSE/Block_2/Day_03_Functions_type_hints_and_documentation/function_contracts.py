# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Design a documented and validated function
# Concepts: type hints, docstring, validation, pure function
# Teaching task: Add a test for a negative maximum score.
# Important note: Type hints communicate intent but do not validate values automatically.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: function contracts, hints and validation."""


def normalise_score(score: float, maximum: float) -> float:
    """Return score as a value from 0 to 1.

    Args:
        score: Observed score, inclusive from 0 to maximum.
        maximum: Largest possible score; it must be greater than zero.

    Raises:
        ValueError: If maximum is invalid or score lies outside the range.
    """

    if maximum <= 0:
        raise ValueError("maximum must be greater than zero")
    if not 0 <= score <= maximum:
        raise ValueError("score must be between zero and maximum")
    return score / maximum


examples = [(36, 50), (18, 20), (0, 10)]
for observed_score, maximum_score in examples:
    result = normalise_score(observed_score, maximum_score)
    print(f"{observed_score}/{maximum_score} -> {result:.2f}")
