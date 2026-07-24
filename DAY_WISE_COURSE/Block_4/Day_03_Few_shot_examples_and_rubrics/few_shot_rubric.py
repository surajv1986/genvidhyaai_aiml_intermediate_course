# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Score example outputs with an explicit rubric
# Concepts: few-shot example, criterion, weighted score, feedback
# Teaching task: Add a boundary example and revise one rubric criterion.
# Important note: A rubric makes judgement visible but still requires human review.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: score example outputs with a visible rubric."""

rubric = {
    "states_claim": 2,
    "cites_evidence": 3,
    "marks_uncertainty": 2,
    "avoids_new_facts": 3,
}

examples = [
    {
        "name": "evidence-linked",
        "checks": {
            "states_claim": True,
            "cites_evidence": True,
            "marks_uncertainty": True,
            "avoids_new_facts": True,
        },
    },
    {
        "name": "confident-inference",
        "checks": {
            "states_claim": True,
            "cites_evidence": False,
            "marks_uncertainty": False,
            "avoids_new_facts": False,
        },
    },
]

maximum_score = sum(rubric.values())
for example in examples:
    score = sum(
        rubric[criterion]
        for criterion, passed in example["checks"].items()
        if passed
    )
    failed = [
        criterion for criterion, passed in example["checks"].items() if not passed
    ]
    print(example["name"], f"{score}/{maximum_score}", "improve:", failed)
