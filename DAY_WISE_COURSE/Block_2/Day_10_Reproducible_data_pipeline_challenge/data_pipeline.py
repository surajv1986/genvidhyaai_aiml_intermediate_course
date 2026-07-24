# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Run a deterministic ingest-clean-summarise-write pipeline
# Concepts: stage functions, immutable input, validation, run summary
# Teaching task: Run twice and compare the output contents.
# Important note: Never overwrite the raw source while cleaning.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: a deterministic raw-to-report data pipeline."""

import csv
from collections import defaultdict
from pathlib import Path


def ingest(path: Path) -> list[dict[str, str]]:
    """Read the raw source without modifying it."""

    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def clean(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    """Validate, normalise and return new records."""

    cleaned: list[dict[str, object]] = []
    for row in rows:
        learner = row["learner"].strip()
        group = row["group"].strip().upper()
        try:
            attended = int(row["attended"])
            total = int(row["total"])
        except ValueError:
            print("Rejected non-integer row:", row)
            continue
        if not learner or total <= 0 or not 0 <= attended <= total:
            print("Rejected invalid row:", row)
            continue
        cleaned.append(
            {
                "learner": learner,
                "group": group,
                "attendance_rate": round(attended / total, 3),
            }
        )
    return cleaned


def summarise(rows: list[dict[str, object]]) -> dict[str, float]:
    """Calculate one mean attendance rate per group."""

    groups: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        groups[str(row["group"])].append(float(row["attendance_rate"]))
    return {group: round(sum(values) / len(values), 3) for group, values in groups.items()}


raw_path = Path(__file__).with_name("raw_attendance.csv")
clean_rows = clean(ingest(raw_path))
summary = summarise(clean_rows)

output_path = Path(__file__).with_name("attendance_summary.txt")
output_path.write_text(
    "\n".join(f"{group}: {rate:.3f}" for group, rate in sorted(summary.items())) + "\n",
    encoding="utf-8",
)
print("Clean rows:", len(clean_rows))
print("Saved:", output_path.name)
