# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Validate simulated structured model output
# Concepts: JSON schema idea, required keys, type checks, allowed labels
# Teaching task: Add a malformed output and trace the rejection reason.
# Important note: Valid structure does not guarantee truthful content.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: validate simulated structured model outputs."""

from typing import Any

ALLOWED_LABELS = {"supported", "unsupported", "needs_review"}


def validate_output(candidate: dict[str, Any]) -> tuple[bool, list[str]]:
    """Check a small output contract and return every visible problem."""

    errors: list[str] = []
    required_keys = {"label", "confidence", "evidence"}
    missing = required_keys - candidate.keys()
    if missing:
        errors.append(f"missing keys: {sorted(missing)}")
        return False, errors

    if candidate["label"] not in ALLOWED_LABELS:
        errors.append("label is not allowed")
    if not isinstance(candidate["confidence"], (int, float)):
        errors.append("confidence must be numeric")
    elif not 0 <= candidate["confidence"] <= 1:
        errors.append("confidence must be between 0 and 1")
    if not isinstance(candidate["evidence"], list):
        errors.append("evidence must be a list")

    return not errors, errors


simulated_outputs = [
    {"label": "supported", "confidence": 0.82, "evidence": ["source-2"]},
    {"label": "certain", "confidence": 1.4, "evidence": "source-2"},
    {"label": "needs_review", "evidence": []},
]

for index, output in enumerate(simulated_outputs, start=1):
    valid, errors = validate_output(output)
    print(f"Output {index}: valid={valid}; errors={errors}")
