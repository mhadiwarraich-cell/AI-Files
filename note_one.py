
import math
from collections import Counter
from samples import SAMPLES


def char_trigrams(text):
    text = " " + text.lower() + " "
    return Counter(
        text[i:i+3] for i in range(len(text)-2)
    )


PROFILES = {
    language: char_trigrams(text)
    for language, text in SAMPLES.items()
}


def cosine(p, q):
    dot = sum(p[g] * q[g] for g in p if g in q)

    a = math.sqrt(sum(v**2 for v in p.values()))
    b = math.sqrt(sum(v**2 for v in q.values()))

    if a == 0 or b == 0:
        return 0

    return dot / (a * b)


def rank_languages(text):
    mystery = char_trigrams(text)

    scores = {
        lang: cosine(mystery, profile)
        for lang, profile in PROFILES.items()
    }

    return dict(sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    ))


def detect(text):
    if not text.strip():
        return "Unknown"

    scores = rank_languages(text)
    best = max(scores, key=scores.get)

    if scores[best] < 0.15:
        return "Unknown"

    return best


def clues(text, language, n=8):
    mystery = set(char_trigrams(text))
    profile = PROFILES[language]

    shared = [g for g in profile if g in mystery]

    return sorted(
        shared,
        key=lambda g: profile[g],
        reverse=True
    )[:n]


def count_words(text):
    return len(text.split())


def test_languages():
    for language, text in SAMPLES.items():
        print(language, "=>", detect(text))


if __name__ == "__main__":
    test_languages()
