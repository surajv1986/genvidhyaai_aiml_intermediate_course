# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Evaluate retrieval and refusal across saved test cases
# Concepts: evaluation dataset, expected source, refusal, pass rate, failure analysis
# Teaching task: Add one paraphrased case and explain any failure.
# Important note: A small test set is a starting point, not proof of reliability.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: evaluate retrieval and safe refusal."""

import csv
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MINIMUM_SIMILARITY = 0.18

with Path(__file__).with_name("knowledge_chunks.csv").open(
    newline="", encoding="utf-8"
) as source:
    chunks = list(csv.DictReader(source))

cases = json.loads(
    Path(__file__).with_name("eval_cases.json").read_text(encoding="utf-8")
)
vectoriser = TfidfVectorizer(stop_words="english")
chunk_matrix = vectoriser.fit_transform([chunk["text"] for chunk in chunks])

passes = 0
for case in cases:
    scores = cosine_similarity(vectoriser.transform([case["question"]]), chunk_matrix)[0]
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])
    predicted_source = chunks[best_index]["source_id"]
    refused = best_score < MINIMUM_SIMILARITY

    if case["expected_source"] is None:
        passed = refused
    else:
        passed = not refused and predicted_source == case["expected_source"]
    passes += int(passed)

    print(
        case["case_id"],
        "PASS" if passed else "FAIL",
        {"source": predicted_source, "score": round(best_score, 3), "refused": refused},
    )

print("Pass rate:", f"{passes}/{len(cases)} = {passes / len(cases):.1%}")
