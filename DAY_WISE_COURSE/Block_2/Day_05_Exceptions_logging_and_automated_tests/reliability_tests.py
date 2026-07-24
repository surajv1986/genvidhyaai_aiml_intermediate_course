# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Combine exceptions, logging and automated unit tests
# Concepts: ValueError, logging, unittest, boundary test
# Teaching task: Add tests for 0 percent and 100 percent.
# Important note: Logs should explain behaviour without storing sensitive learner data.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: clear exceptions, useful logging and unit tests."""

import logging
import unittest

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
LOGGER = logging.getLogger(__name__)


def parse_percentage(text: str) -> float:
    """Convert text to a percentage from 0 to 100 or raise ValueError."""

    try:
        value = float(text)
    except ValueError as error:
        raise ValueError("percentage must be numeric") from error

    if not 0 <= value <= 100:
        raise ValueError("percentage must be between 0 and 100")
    LOGGER.info("Validated a percentage value")
    return value


class ParsePercentageTests(unittest.TestCase):
    """Repeatable checks for normal, boundary and invalid behaviour."""

    def test_normal_value(self) -> None:
        self.assertEqual(parse_percentage("72.5"), 72.5)

    def test_non_numeric_value(self) -> None:
        with self.assertRaisesRegex(ValueError, "numeric"):
            parse_percentage("seventy")

    def test_out_of_range_value(self) -> None:
        with self.assertRaisesRegex(ValueError, "between"):
            parse_percentage("120")


if __name__ == "__main__":
    unittest.main(verbosity=2)
