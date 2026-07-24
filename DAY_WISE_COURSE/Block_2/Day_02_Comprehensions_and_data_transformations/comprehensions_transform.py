# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Transform and filter values with readable comprehensions
# Concepts: list comprehension, dictionary comprehension, condition
# Teaching task: Rewrite one comprehension as a loop and compare clarity.
# Important note: Avoid nested comprehensions when the logic becomes difficult to explain.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 2: readable comprehension-based transformations."""

temperatures_celsius = [12, 18, None, 24, 31, -5]

# Filter out missing readings before performing arithmetic.
valid_temperatures = [
    value for value in temperatures_celsius if value is not None
]

# Transform every valid Celsius value into Fahrenheit.
temperatures_fahrenheit = [
    round((value * 9 / 5) + 32, 1) for value in valid_temperatures
]

# Build a mapping only when the transformation remains easy to explain.
temperature_lookup = {
    celsius: fahrenheit
    for celsius, fahrenheit in zip(valid_temperatures, temperatures_fahrenheit)
}

print("Valid Celsius readings:", valid_temperatures)
print("Fahrenheit readings:", temperatures_fahrenheit)
print("Lookup:", temperature_lookup)
