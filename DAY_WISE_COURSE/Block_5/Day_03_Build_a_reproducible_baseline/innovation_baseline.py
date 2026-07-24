# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Provide a transparent retriever baseline for the final project
# Concepts: reproducible input, ranking, threshold, test case, limitation
# Teaching task: Adapt the knowledge base and rerun the unchanged tests.
# Important note: Improve only after recording baseline evidence.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 5: transparent retrieval baseline for project work."""

import csv
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

THRESHOLD = 0.18


def load_knowledge() -> list[dict[str, str]]:
    """Load versioned local evidence stored beside this program."""

    with Path(__file__).with_name("knowledge_chunks.csv").open(
        newline="", encoding="utf-8"
    ) as source:
        return list(csv.DictReader(source))


knowledge = load_knowledge()
vectoriser = TfidfVectorizer(stop_words="english")
matrix = vectoriser.fit_transform([item["text"] for item in knowledge])


def retrieve(question: str) -> dict[str, object]:
    """Return the best source and score, or an explicit refusal."""

    scores = cosine_similarity(vectoriser.transform([question]), matrix)[0]
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])
    if best_score < THRESHOLD:
        return {"status": "refused", "source": None, "score": round(best_score, 3)}
    return {
        "status": "retrieved",
        "source": knowledge[best_index]["source_id"],
        "score": round(best_score, 3),
        "text": knowledge[best_index]["text"],
    }


baseline_cases = [
    "What attendance percentage is required?",
    "Where can I get course support?",
    "Who is the president of another country?",
]
for case in baseline_cases:
    print(case, "->", retrieve(case))

# Day 4 adds eval_cases.json beside this same program. When present, reuse the
# saved cases instead of inventing a new test after making improvements.
evaluation_path = Path(__file__).with_name("eval_cases.json")
if evaluation_path.exists():
    cases = json.loads(evaluation_path.read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        result = retrieve(case["question"])
        expected_source = case["expected_source"]
        case_passed = (
            result["status"] == "refused"
            if expected_source is None
            else result.get("source") == expected_source
        )
        passed += int(case_passed)
        print(case["case_id"], "PASS" if case_passed else "FAIL", result)
    print("Saved evaluation result:", f"{passed}/{len(cases)}")
