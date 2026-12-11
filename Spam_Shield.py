SPAM_WORDS = {
    "free": 2, "winer": 3, "won": 3, "prize": 3, "lottery": 3,
    "urgent": 2, "click": 2, "claim": 2, "cash": 3, "verify": 2,
    "congratulations": 3, "offer": 2, "limited": 2, "winner": 3, "reward": 3,
    "exclusive": 2, "bonus": 2, "deal": 2, "promotion": 2, "gift": 2,
    "subscribe": 2, "buy": 2, "cheap": 2, "discount": 2, "sale": 2,
    "urgent": 2, "act now": 2, "risk-free": 2, "guarantee": 2, "trial": 2,
    "click here": 2, "limited time": 2, "special offer": 2, "instant": 2, "winner": 3, "prizes": 3, "cash prize": 3,
    "lottery winner": 3, "free gift": 2, "exclusive deal": 2, "limited offer": 2, "urgent response": 2, "act fast": 2, "claim your prize": 3,
    "click to claim": 2, "risk free": 2, "guaranteed": 2, "trial offer": 2, "subscribe now": 2, "buy now": 2, "cheap deal": 2, "discount offer": 2, "sale ends soon": 2,
    "urgent action required": 2, "act now to claim": 2, "limited time offer": 2, "special promotion": 2, "instant access": 2, "winner announcement": 3, "prizes await": 3, "cash rewards": 3, "lottery jackpot": 3, "free entry": 2,
    "exclusive access": 2, "limited edition": 2, "urgent notification": 2, "act now to win": 2, "claim your reward": 3, "click to win": 2, "risk free trial": 2, "guaranteed results": 2, "trial period": 2, "subscribe for updates": 2, "buy one get one": 2, "cheap prices": 2, "discount code": 2, "sale alert": 2,
    "urgent message": 2, "act now to claim your prize": 3,
}


THRESHOLD = 4
USE_LEET =  False

LEET = str.maketrans("13450@$", "ieasoas")
PUNCTUATION = ".,!?;:()[]{}<>\"'`~@#$%^&*-_=+|\\/"

def clean_word(word):
    word = word.lower()
    if USE_LEET:
        word = word.translate(LEET)
    return word.strip(PUNCTUATION)

def tokenize(message):
    words = []
    for word in message.split():
        cleaned = clean_word(word)
        if cleaned:
            words.append(cleaned)
        return words
    
def spam_score(message):
    score = 0
    for word in tokenize(message):
        score += SPAM_WORDS.get(word, 0)
    return score

def classify(message):
    if spam_score(message) >= THRESHOLD:
        return "SPAM"
    return "SAFE"


def explain(message):
    return [word for word in tokenize(message) if word in SPAM_WORDS]



    
TEST_MESSAGES = [

("Congratulations! You WON a free iPhone. Click now to claim", "SPAM"),

("URGENT: verify your account or it will be blocked", "SPAM"),

("Claim your cash prize before midnight", "SPAM"),

("Hey, are we still meeting at 5?", "SAFE"),

("Your free coding class starts at 5 PM today", "SAFE"),

("Mom says dinner is ready, come down now", "SAFE"),

("W1NNER!!! cl1ck here for your pr1ze", "SPAM"),

("Limited offer: free cash for new users, claim now", "SPAM"),

("Click the link in the class group to join the free quiz now", "SAFE"),

("Your bank account statement for March is ready", "SAFE"),

]
def run_tests():
    correct = false_positives = false_negatives = 0
    for message, expected in TEST_MESSAGES:
        result = classify(message)
        if result == expected:
            correct += 1
            mark = "OK"
        elif result == "SPAM":
            false_positives += 1
            mark = "FP"  # a safe message wrongly blocked
        else:
            false_negatives += 1
            mark = "FN"  # spam that slipped through
        print(f"{mark}  {result}  score={spam_score(message):>2}  {message}")
    print(f"\nAccuracy: {correct}/{len(TEST_MESSAGES)}")
    print(f"False positives (safe messages blocked): {false_positives}")
    print(f"False negatives (spam that got through): {false_negatives}") 
       
    
if __name__ == "__main__":
    run_tests()
    print("\nType a message to check it, or 'quit' to stop.")
    while True:
        message = input("\n> ")
        if message.strip().lower() == "quit":
            break
        print(f"{classify(message)} | score: {spam_score(message)} | flagged: {explain(message)}")