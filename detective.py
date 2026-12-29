import math
from collections import Counter
from samples import SAMPLES

def char_trigrams(text):
    text = " " + text.lower() + " "
    return Counter(text[i:i+3] for i in range(len(text)-2))

# Create language fingerprints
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

def detect(text):
    mystery = char_trigrams(text)

    scores = {
        lang: cosine(mystery, profile)
        for lang, profile in PROFILES.items()
    }

    best = max(scores, key=scores.get)

    if scores[best] < 0.15:
        return "Unknown"

    return best, scores
