# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Validate nested API-style JSON before analysis
# Concepts: json, required fields, type check, rejected records, CSV output
# Teaching task: Add a record with a missing sensor identifier.
# Important note: Schema changes should fail clearly instead of silently corrupting data.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: validate offline API-style JSON records."""

import csv
import json
from pathlib import Path
from typing import Any


def validate_record(record: dict[str, Any]) -> tuple[bool, str]:
    """Return validity and a human-readable reason."""

    required = {"sensor_id", "timestamp", "value"}
    missing = required - record.keys()
    if missing:
        return False, f"missing fields: {sorted(missing)}"
    if not isinstance(record["sensor_id"], str) or not record["sensor_id"].strip():
        return False, "sensor_id must be non-empty text"
    if not isinstance(record["value"], (int, float)):
        return False, "value must be numeric"
    return True, "accepted"


input_path = Path(__file__).with_name("sensor_response.json")
payload = json.loads(input_path.read_text(encoding="utf-8"))

accepted: list[dict[str, Any]] = []
for record in payload.get("readings", []):
    valid, reason = validate_record(record)
    print(record.get("sensor_id", "<missing>"), "->", reason)
    if valid:
        accepted.append(record)

output_path = Path(__file__).with_name("validated_sensor_readings.csv")
with output_path.open("w", newline="", encoding="utf-8") as output_file:
    writer = csv.DictWriter(output_file, fieldnames=["sensor_id", "timestamp", "value"])
    writer.writeheader()
    writer.writerows(accepted)

print("Accepted records:", len(accepted))
print("Saved:", output_path.name)
