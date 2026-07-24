# GENAI VIDYA INTERMEDIATE — INSTRUCTOR-READY PROGRAM
# Purpose: Introduce tokens and vector similarity without an online model
# Concepts: tokenisation, bag of words, sparse vector, cosine similarity
# Teaching task: Add a sentence with synonyms and inspect the limitation.
# Important note: Bag-of-words vectors are an analogy, not transformer embeddings.
# Suggested flow: predict → run → explain → modify → test → interpret.
"""Intermediate Block 4: token vectors as an embedding analogy.

This bag-of-words example is deliberately simpler than transformer embeddings.
"""

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sentences = [
    "Python data analysis uses tables",
    "Tables support Python machine learning",
    "Watercolour painting uses colour and paper",
]

vectoriser = CountVectorizer()
vectors = vectoriser.fit_transform(sentences)
similarities = cosine_similarity(vectors)

print("Vocabulary:", vectoriser.get_feature_names_out().tolist())
print("Vector matrix:\n", vectors.toarray())
print("Cosine similarity matrix:\n", similarities.round(3))
print("Sentence 0 is closer to sentence 1 because they share represented tokens.")
