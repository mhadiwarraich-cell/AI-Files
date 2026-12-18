
urgent_words = {
    "allergy": 5,
    "allergic": 5,
    "emergency": 5,
    "urgent": 4,
    "immediately": 4,
    "cancel": 3,
    "refund": 2,
    "broken": 3,
    "wrong": 2,
    "missing": 3,
    "complaint": 2,
    "sick": 5
}

normal_words = {
    "hello": 1,
    "thanks": 2,
    "thank": 2,
    "menu": 2,
    "price": 2,
    "opening": 2,
    "hours": 2,
    "information": 2,
    "available": 2,
    "question": 1,
    "order": 1
}

messages = [
    ("I have a serious nut allergy in my cake order", "URGENT"),
    ("Hello, what time does the bakery open?", "NORMAL"),
    ("My birthday cake is missing and I need it immediately", "URGENT"),
    ("Thank you for the lovely bread", "NORMAL"),
    ("I received the wrong cake for my wedding", "URGENT"),
    ("Can I see your bakery menu and prices?", "NORMAL"),
    ("This cake made my child sick", "URGENT"),
    ("What products are available today?", "NORMAL"),
    ("I need an urgent refund for my order", "URGENT"),
    ("Hello, I have a question about opening hours", "NORMAL"),
    ("My order is broken and I want a refund", "URGENT"),
    ("Thank you for your excellent service", "NORMAL")
]

def calculate_score(message):
    words = message.lower().split()
    score = 0

    for word in words:
        word = word.strip(".,!?;:")

        if word in urgent_words:
            score += urgent_words[word]

        if word in normal_words:
            score -= normal_words[word]

    return score

def classify_message(message):
    score = calculate_score(message)

    if score >= 3:
        return "URGENT"
    else:
        return "NORMAL"

correct = 0
mistakes = 0

print("=" * 55)
print("       BAKERY HELP DESK SPAM SHIELD")
print("=" * 55)

for message, actual_label in messages:

    predicted_label = classify_message(message)
    score = calculate_score(message)

    print("\nMessage:", message)
    print("Weighted Score:", score)
    print("Actual Category:", actual_label)
    print("Predicted Category:", predicted_label)

    if predicted_label == actual_label:
        print("Result: CORRECT")
        correct += 1
    else:
        print("Result: MISTAKE")
        mistakes += 1

print("\n" + "=" * 55)
print("             FINAL RESULTS")
print("=" * 55)

print("Total Messages:", len(messages))
print("Correct Predictions:", correct)
print("Mistakes:", mistakes)

accuracy = (correct / len(messages)) * 100

print("Accuracy:", round(accuracy, 2), "%")

print("=" * 55)

if mistakes == 0:
    print("Excellent! All messages were sorted correctly.")
else:
    print("Some messages were sorted incorrectly.")
