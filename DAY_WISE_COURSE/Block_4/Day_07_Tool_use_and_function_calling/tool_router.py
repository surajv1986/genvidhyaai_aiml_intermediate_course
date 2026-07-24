# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Route validated requests to permitted local tools
# Concepts: tool schema, argument validation, allow-list, approval boundary
# Teaching task: Add a read-only calculator tool with strict numeric arguments.
# Important note: Consequential or mutating tools should require confirmation.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: route requests to an allow-listed local tool."""

from typing import Any, Callable


def lookup_class_time(arguments: dict[str, Any]) -> str:
    """Return one read-only timetable result."""

    timetable = {"python": "Tuesday 17:00", "machine learning": "Thursday 17:00"}
    course = arguments.get("course")
    if not isinstance(course, str) or not course.strip():
        raise ValueError("course must be non-empty text")
    return timetable.get(course.lower(), "No approved timetable entry found.")


def calculate_mean(arguments: dict[str, Any]) -> str:
    """Calculate a mean after strict numeric-list validation."""

    values = arguments.get("values")
    if not isinstance(values, list) or not values:
        raise ValueError("values must be a non-empty list")
    if not all(isinstance(value, (int, float)) for value in values):
        raise ValueError("every value must be numeric")
    return str(sum(values) / len(values))


TOOLS: dict[str, Callable[[dict[str, Any]], str]] = {
    "lookup_class_time": lookup_class_time,
    "calculate_mean": calculate_mean,
}


def execute_tool(name: str, arguments: dict[str, Any]) -> str:
    """Execute only a named tool from the explicit allow-list."""

    if name not in TOOLS:
        raise ValueError(f"tool not permitted: {name}")
    return TOOLS[name](arguments)


requests = [
    ("lookup_class_time", {"course": "Python"}),
    ("calculate_mean", {"values": [72, 84, 90]}),
]
for tool_name, tool_arguments in requests:
    print(tool_name, "->", execute_tool(tool_name, tool_arguments))
