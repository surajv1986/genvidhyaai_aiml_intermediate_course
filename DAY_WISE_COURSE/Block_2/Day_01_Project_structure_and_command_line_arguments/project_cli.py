# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Run a portable script with explicit command-line inputs
# Concepts: argparse, pathlib, main function, output directory
# Teaching task: Change the learner name and output directory from the terminal.
# Important note: Paths should be created relative to explicit inputs, not one computer.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: a portable command-line program entry point."""

import argparse
from pathlib import Path


def parse_arguments() -> argparse.Namespace:
    """Describe and read the program's command-line contract."""

    parser = argparse.ArgumentParser(description="Create a small learner report.")
    parser.add_argument("--name", default="Asha", help="Learner name for the report")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("generated_reports"),
        help="Folder in which the text report will be created",
    )
    return parser.parse_args()


def main() -> None:
    """Create the requested output folder and write one deterministic report."""

    arguments = parse_arguments()
    arguments.output.mkdir(parents=True, exist_ok=True)
    report_path = arguments.output / "learner_report.txt"
    report_path.write_text(
        f"Learner: {arguments.name}\nLevel: Intermediate\n",
        encoding="utf-8",
    )
    print("Created:", report_path.resolve())


if __name__ == "__main__":
    main()
