
happy_words = {
    "good": 2,
    "great": 3,
    "excellent": 4,
    "delicious": 4,
    "fresh": 2,
    "tasty": 3,
    "friendly": 3,
    "love": 3,
    "amazing": 4,
    "clean": 2,
    "happy": 3,
    "wonderful": 4
}

unhappy_words = {
    "bad": 2,
    "awful": 4,
    "terrible": 4,
    "cold": 2,
    "dirty": 3,
    "rude": 3,
    "slow": 2,
    "expensive": 2,
    "disgusting": 4,
    "hate": 3,
    "unhappy": 3,
    "poor": 2
}

comments = [
    ("The food was delicious and fresh", "HAPPY"),
    ("The service was terrible and slow", "UNHAPPY"),
    ("The food was okay today", "OK"),
    ("The staff were friendly and helpful", "HAPPY"),
    ("The canteen was dirty and cold", "UNHAPPY"),
    ("I had lunch today", "OK"),
    ("The food was not good", "UNHAPPY"),
    ("The service was not bad", "HAPPY"),
    ("The meal was excellent", "HAPPY"),
    ("The food was awful", "UNHAPPY"),
    ("The prices were normal", "OK"),
    ("The food was not delicious", "UNHAPPY")
]

def analyse_comment(comment):
    words = comment.lower().split()
    happy_score = 0
    unhappy_score = 0

    for i, word in enumerate(words):
        word = word.strip(".,!?;:")

        if word in happy_words:
            points = happy_words[word]

            if i > 0 and words[i - 1].strip(".,!?;:") == "not":
                unhappy_score += points
            else:
                happy_score += points

        elif word in unhappy_words:
            points = unhappy_words[word]

            if i > 0 and words[i - 1].strip(".,!?;:") == "not":
                happy_score += points
            else:
                unhappy_score += points

    if happy_score > unhappy_score:
        mood = "HAPPY"
    elif unhappy_score > happy_score:
        mood = "UNHAPPY"
    else:
        mood = "OK"

    return mood, happy_score, unhappy_score

correct = 0
mistakes = 0

print("=" * 55)
print("          CANTEEN COMMENT BOX")
print("             REVIEW MOOD METER")
print("=" * 55)

for comment, actual_mood in comments:

    predicted_mood, happy, unhappy = analyse_comment(comment)

    print("\nComment:", comment)
    print("Happy Points:", happy)
    print("Unhappy Points:", unhappy)
    print("Actual Mood:", actual_mood)
    print("Predicted Mood:", predicted_mood)

    if predicted_mood == actual_mood:
        print("Result: CORRECT")
        correct += 1
    else:
        print("Result: MISTAKE")
        mistakes += 1

print("\n" + "=" * 55)
print("                 FINAL RESULTS")
print("=" * 55)

print("Total Comments:", len(comments))
print("Correct Predictions:", correct)
print("Mistakes:", mistakes)

accuracy = (correct / len(comments)) * 100

print("Accuracy:", round(accuracy, 2), "%")
print("=" * 55)
