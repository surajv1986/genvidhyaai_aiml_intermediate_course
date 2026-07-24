# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Model structured readings with a dataclass
# Concepts: dataclass, fields, post-initialisation validation, method
# Teaching task: Add a unit field and protect the allowed units.
# Important note: Validation should preserve meaningful object invariants.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: structured records with dataclass validation."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SensorReading:
    """One immutable sensor observation."""

    timestamp: datetime
    sensor_name: str
    value: float

    def __post_init__(self) -> None:
        """Reject an empty sensor name at object creation time."""

        if not self.sensor_name.strip():
            raise ValueError("sensor_name must not be empty")

    def within_range(self, low: float, high: float) -> bool:
        """Return whether value lies inside the inclusive expected range."""

        return low <= self.value <= high


readings = [
    SensorReading(datetime(2026, 8, 1, 9, 0), "room_temperature", 26.5),
    SensorReading(datetime(2026, 8, 1, 10, 0), "room_temperature", 31.2),
]

for reading in readings:
    print(reading.timestamp.time(), reading.value, reading.within_range(18, 30))
