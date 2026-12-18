
import string

PET_ITEMS = [
    "dog food",
    "cat food",
    "puppy food",
    "kitten food",
    "bird cage",
    "fish tank",
    "rabbit hutch",
    "dog collar",
    "cat collar",
    "dog leash",
    "cat litter",
    "dog shampoo",
    "pet brush",
    "dog bed",
    "cat bed",
    "hamster cage",
    "bird food",
    "fish food",
    "pet toys",
    "chew toy",
    "dog treats",
    "cat treats",
    "rabbit food",
    "parrot toy",
    "pet carrier"
]

POPULARITY = {
    "dog food": 100,
    "cat food": 95,
    "puppy food": 80,
    "kitten food": 75,
    "bird cage": 60,
    "fish tank": 65,
    "rabbit hutch": 50,
    "dog collar": 85,
    "cat collar": 70,
    "dog leash": 90,
    "cat litter": 88,
    "dog shampoo": 55,
    "pet brush": 45,
    "dog bed": 78,
    "cat bed": 72,
    "hamster cage": 40,
    "bird food": 62,
    "fish food": 68,
    "pet toys": 82,
    "chew toy": 58,
    "dog treats": 92,
    "cat treats": 86,
    "rabbit food": 42,
    "parrot toy": 35,
    "pet carrier": 48
}

USE_KEYBOARD = True
USE_SWAPS = True

KEY_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]

KEY_POS = {}

for row_index, row in enumerate(KEY_ROWS):
    for column_index, letter in enumerate(row):
        KEY_POS[letter] = (row_index, column_index)


def are_neighbours(a, b):
    if a not in KEY_POS or b not in KEY_POS:
        return False

    row_a, col_a = KEY_POS[a]
    row_b, col_b = KEY_POS[b]

    return abs(row_a - row_b) <= 1 and abs(col_a - col_b) <= 1


def change_cost(a, b):
    if a == b:
        return 0

    if USE_KEYBOARD and are_neighbours(a, b):
        return 0.5

    return 1


def build_table(word_a, word_b):
    word_a = word_a.lower()
    word_b = word_b.lower()

    rows = len(word_a) + 1
    columns = len(word_b) + 1

    table = [[0 for _ in range(columns)] for _ in range(rows)]

    for i in range(rows):
        table[i][0] = i

    for j in range(columns):
        table[0][j] = j

    for i in range(1, rows):
        for j in range(1, columns):
            cost = change_cost(word_a[i - 1], word_b[j - 1])

            table[i][j] = min(
                table[i - 1][j] + 1,
                table[i][j - 1] + 1,
                table[i - 1][j - 1] + cost
            )

            if (
                USE_SWAPS
                and i > 1
                and j > 1
                and word_a[i - 1] == word_b[j - 2]
                and word_a[i - 2] == word_b[j - 1]
            ):
                table[i][j] = min(
                    table[i][j],
                    table[i - 2][j - 2] + 1
                )

    return table


def edit_distance(word_a, word_b):
    table = build_table(word_a, word_b)
    return table[-1][-1]


def max_typos(query):
    return max(1, len(query) // 4)


def suggest(query):
    query = query.lower().strip()

    if not query:
        return []

    results = []

    for item in PET_ITEMS:
        distance = edit_distance(query, item)

        if distance <= max_typos(query):
            results.append((item, distance))

    results.sort(
        key=lambda result: (
            result[1],
            -POPULARITY.get(result[0], 0)
        )
    )

    return results


def did_you_mean(query):
    results = suggest(query)

    if not results:
        return "Sorry, no matching pet products found."

    best_match = results[0][0]

    if query.lower().strip() == best_match:
        return "Exact match found: " + best_match

    return "Did you mean: " + best_match + "?"


TYPOS = [
    "dog foood",
    "cat fud",
    "puppy fud",
    "dog colar",
    "cat littr",
    "fish tank",
    "dog treets"
]


def score_version():
    correct = 0

    for typo in TYPOS:
        results = suggest(typo)

        if results:
            correct += 1

    return correct


def ab_test():
    global USE_KEYBOARD, USE_SWAPS

    saved = USE_KEYBOARD, USE_SWAPS

    results = []

    USE_KEYBOARD = False
    USE_SWAPS = False
    results.append(score_version())

    USE_KEYBOARD = True
    USE_SWAPS = False
    results.append(score_version())

    USE_KEYBOARD = True
    USE_SWAPS = True
    results.append(score_version())

    USE_KEYBOARD, USE_SWAPS = saved

    return {
        "Version A": results[0],
        "Version B": results[1],
        "Version C": results[2]
    }


if __name__ == "__main__":
    print("PET ONE SEARCH")
    print("--------------------")

    test_query = "dog foood"

    print("Search:", test_query)
    print(did_you_mean(test_query))

    print("\nSuggestions:")

    for item, distance in suggest(test_query):
        print(item, "Distance:", distance)

    print("\nA/B/C TEST")
    print(ab_test())
