# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Combine local retrieval, grounding and safe refusal
# Concepts: application boundary, evidence, citation, unsupported request
# Teaching task: Complete the system card and extend the knowledge base.
# Important note: The prototype is offline and does not generate free-form answers.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: a bounded local knowledge assistant prototype."""

import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SUPPORTED_TOPICS = {"attendance", "submission", "ai_use", "support"}
MINIMUM_SIMILARITY = 0.18

with Path(__file__).with_name("knowledge_chunks.csv").open(
    newline="", encoding="utf-8"
) as source:
    chunks = list(csv.DictReader(source))

vectoriser = TfidfVectorizer(stop_words="english")
chunk_matrix = vectoriser.fit_transform([chunk["text"] for chunk in chunks])


def respond(question: str) -> dict[str, object]:
    """Return a grounded response object suitable for later validation."""

    scores = cosine_similarity(vectoriser.transform([question]), chunk_matrix)[0]
    best_index = int(scores.argmax())
    score = float(scores[best_index])
    chunk = chunks[best_index]

    if score < MINIMUM_SIMILARITY or chunk["source_id"] not in SUPPORTED_TOPICS:
        return {
            "status": "refused",
            "answer": "The approved notes do not support this request.",
            "source": None,
        }
    return {
        "status": "grounded",
        "answer": chunk["text"],
        "source": chunk["source_id"],
        "similarity": round(score, 3),
    }


for question in [
    "May I use AI to draft my project?",
    "What is the weather tomorrow?",
]:
    print("\nQuestion:", question)
    print("Response:", respond(question))
