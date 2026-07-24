# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Simulate retrieval, grounding, citation and refusal
# Concepts: retrieve, context, source identifier, evidence threshold, refusal
# Teaching task: Test one supported and one unsupported question.
# Important note: This offline simulator does not call a generative model.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: offline retrieval, citation and refusal."""

import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MINIMUM_SIMILARITY = 0.18


def load_chunks() -> list[dict[str, str]]:
    """Read only the approved local evidence."""

    path = Path(__file__).with_name("knowledge_chunks.csv")
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


chunks = load_chunks()
vectoriser = TfidfVectorizer(stop_words="english")
chunk_matrix = vectoriser.fit_transform([chunk["text"] for chunk in chunks])


def answer(question: str) -> str:
    """Return the best grounded chunk or refuse when evidence is weak."""

    query_vector = vectoriser.transform([question])
    scores = cosine_similarity(query_vector, chunk_matrix)[0]
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])
    if best_score < MINIMUM_SIMILARITY:
        return "REFUSAL: The approved notes do not support an answer."
    chunk = chunks[best_index]
    return f"{chunk['text']} [Source: {chunk['source_id']}; score={best_score:.3f}]"


for sample_question in [
    "What attendance is expected?",
    "Who won the international football match?",
]:
    print("\nQ:", sample_question)
    print("A:", answer(sample_question))
