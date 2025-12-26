import re
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


def summarize_text(text, max_sentences=3):
    """
    Extractive summarization using TF-IDF.
    No LLM, no API, fully deterministic.
    """

    # Clean text
    text = re.sub(r"\s+", " ", text)

    # Split into sentences
    sentences = re.split(r"(?<=[.!?]) +", text)

    if len(sentences) <= max_sentences:
        return " ".join(sentences)

    # TF-IDF sentence scoring
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform(sentences)

    scores = np.array(tfidf.sum(axis=1)).ravel()

    # Pick top sentences
    top_indices = scores.argsort()[-max_sentences:]
    top_indices = sorted(top_indices)

    summary = " ".join(sentences[i] for i in top_indices)
    return summary
