# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Rank local knowledge chunks by TF-IDF similarity
# Concepts: chunk, TF-IDF, cosine similarity, ranking, threshold
# Teaching task: Ask a paraphrased and an unsupported question.
# Important note: The highest-scoring chunk can still be irrelevant.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: rank approved chunks with local TF-IDF."""

import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_chunks(path: Path) -> list[dict[str, str]]:
    """Load the approved local knowledge base."""

    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


chunks = load_chunks(Path(__file__).with_name("knowledge_chunks.csv"))
vectoriser = TfidfVectorizer(stop_words="english")
chunk_matrix = vectoriser.fit_transform([chunk["text"] for chunk in chunks])

questions = [
    "What attendance percentage is required?",
    "When must projects be submitted?",
    "What is today's cafeteria menu?",
]

for question in questions:
    query_vector = vectoriser.transform([question])
    scores = cosine_similarity(query_vector, chunk_matrix)[0]
    ranked_indices = scores.argsort()[::-1]
    print("\nQuestion:", question)
    for index in ranked_indices[:2]:
        print(chunks[index]["source_id"], round(float(scores[index]), 3),
              chunks[index]["title"])
