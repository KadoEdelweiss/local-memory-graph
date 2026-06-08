from __future__ import annotations

from collections import Counter
import math
import re


TOKEN_RE = re.compile(r"[a-zA-Zа-яА-ЯёЁ0-9][a-zA-Zа-яА-ЯёЁ0-9_-]{2,}")

STOPWORDS = {
    "about",
    "after",
    "again",
    "also",
    "and",
    "because",
    "between",
    "from",
    "into",
    "this",
    "that",
    "their",
    "there",
    "with",
    "without",
    "the",
    "для",
    "как",
    "или",
    "это",
    "что",
    "над",
    "под",
    "при",
    "про",
    "его",
    "она",
    "они",
    "уже",
    "еще",
    "если",
    "между",
    "чтобы",
}


def tokenize(text: str) -> list[str]:
    return [
        token.lower()
        for token in TOKEN_RE.findall(text)
        if token.lower() not in STOPWORDS and not token.isdigit()
    ]


def keyword_list(text: str, limit: int = 8) -> list[str]:
    counts = Counter(tokenize(text))
    return [word for word, _ in counts.most_common(limit)]


def term_vector(text: str) -> Counter[str]:
    return Counter(tokenize(text))


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    if not left or not right:
        return 0.0
    shared = set(left) & set(right)
    dot = sum(left[token] * right[token] for token in shared)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot / (left_norm * right_norm)


def shared_keywords(left: str, right: str, limit: int = 5) -> list[str]:
    left_counts = term_vector(left)
    right_counts = term_vector(right)
    shared = set(left_counts) & set(right_counts)
    ranked = sorted(shared, key=lambda token: left_counts[token] + right_counts[token], reverse=True)
    return ranked[:limit]
