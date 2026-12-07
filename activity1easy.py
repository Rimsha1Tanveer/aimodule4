# Spam Message Detector for Kids

spam_words = ["free", "winner", "prize", "urgent", "cash", "lottery"]

THRESHOLD = 2


# Calculate the spam score
def spam_score(message):
    score = 0
    message = message.lower()

    for word in spam_words:
        if word in message:
            score = score + 1

    return score


# Find the words that caused the message to be flagged
def explain(message):
    found_words = []
    message = message.lower()

    for word in spam_words:
        if word in message:
            found_words.append(word)

    return found_words


# Decide whether the message is spam or safe
def classify(message):
    score = spam_score(message)

    if score >= THRESHOLD:
        return "This message is SPAM!"
    else:
        return "This message is SAFE!"