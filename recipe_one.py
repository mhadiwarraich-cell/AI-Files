
import math
from collections import Counter

RECIPES = [
    ("Chicken Pasta", "chicken pasta garlic cheese"),
    ("Chocolate Cake", "chocolate sugar flour milk"),
    ("Fruit Salad", "apple banana orange grapes"),
    ("Cheese Pizza", "pizza cheese tomato"),
    ("Vegetable Soup", "carrot potato onion soup")
]


def tokenize(text):
    return text.lower().split()


INDEX = {}

for number, (title, text) in enumerate(RECIPES):
    for word in tokenize(title + " " + text):
        if word not in INDEX:
            INDEX[word] = {}

        INDEX[word][number] = INDEX[word].get(number, 0) + 1


def score_count(query):
    scores = Counter()

    for word in tokenize(query):
        for number, count in INDEX.get(word, {}).items():
            scores[number] += count

    return scores


def score_tf(query):
    scores = Counter()

    for word in tokenize(query):
        for number, count in INDEX.get(word, {}).items():
            scores[number] += count / len(tokenize(RECIPES[number][1]))

    return scores


def score_tfidf(query):
    scores = Counter()

    for word in tokenize(query):
        documents = len(INDEX.get(word, {}))

        if documents:
            weight = math.log(len(RECIPES) / documents)

            for number, count in INDEX[word].items():
                scores[number] += count * weight

    return scores


RANKERS = {
    "COUNT": score_count,
    "TF": score_tf,
    "TF-IDF": score_tfidf
}


def search(query, ranker="TF-IDF"):
    scores = RANKERS[ranker](query)

    results = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        (RECIPES[number][0], round(score, 3))
        for number, score in results
        if score > 0
    ]


if __name__ == "__main__":
    query = input("Search for a recipe: ")

    for title, score in search(query):
        print(title, score)
