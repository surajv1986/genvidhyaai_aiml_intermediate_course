# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Explain a Bayesian update through natural-frequency counts
# Concepts: base rate, sensitivity, false-positive rate, posterior probability
# Teaching task: Change the base rate and compare the positive predictive value.
# Important note: The values are a teaching scenario, not medical guidance.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: explain Bayesian updating with natural frequencies.

The numbers below form a classroom scenario only; they are not medical advice.
"""

population = 1_000
base_rate = 0.02
sensitivity = 0.90
false_positive_rate = 0.08

# Convert probabilities into expected counts so the update is visible.
condition_count = population * base_rate
no_condition_count = population - condition_count
true_positives = condition_count * sensitivity
false_positives = no_condition_count * false_positive_rate
all_positives = true_positives + false_positives

posterior_probability = true_positives / all_positives

print("Expected people with condition:", round(condition_count))
print("Expected true positives:", round(true_positives, 1))
print("Expected false positives:", round(false_positives, 1))
print("P(condition | positive):", round(posterior_probability, 3))
print("The base rate matters because false positives come from a much larger group.")
