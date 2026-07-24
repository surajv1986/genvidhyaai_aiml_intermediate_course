# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Compare a complement-rule calculation with simulation
# Concepts: independent trials, complement, random seed, repeated simulation
# Teaching task: Change the number of die rolls and simulation repetitions.
# Important note: Simulation approximates probability and varies unless the seed is fixed.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 1: calculate and simulate 'at least one success'."""

import random

# Event: at least one six appears in four independent die rolls.
rolls_per_trial = 4
simulation_trials = 20_000

# It is simpler to calculate the complement: no six appears in any roll.
calculated_probability = 1 - (5 / 6) ** rolls_per_trial

random.seed(17)
successes = 0
for _ in range(simulation_trials):
    rolls = [random.randint(1, 6) for _ in range(rolls_per_trial)]
    if 6 in rolls:
        successes += 1

simulated_probability = successes / simulation_trials

print("Calculated probability:", round(calculated_probability, 4))
print("Simulated probability:", round(simulated_probability, 4))
print("Absolute difference:", round(abs(calculated_probability - simulated_probability), 4))
