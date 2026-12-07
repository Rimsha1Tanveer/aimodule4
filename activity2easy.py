
# activity2easy.py
# Simple Review Mood Meter

words = {
    "good": 2,
    "great": 3,
    "amazing": 3,
    "love": 3,
    "fast": 1,
    "nice": 2,
    "excellent": 3,
    "bad": -2,
    "terrible": -3,
    "slow": -1,
    "hate": -3,
    "poor": -2,
    "awful": -3,
    "broken": -2
}


# Check each word in the review
def analyse(review):
    results = []

    for word in review.split():
        clean = word.lower().strip(".,!?;:\"'()")

        points = words.get(clean, 0)

        if points != 0:
            results.append((word, points))
        else:
            results.append((word, 0))

    return results


# Calculate the total score
def mood_score(review):
    total = 0

    for word, points in analyse(review):
        total = total + points

    return total


# Decide the mood
def classify(review):
    score = mood_score(review)

    if score > 0:
        return "POSITIVE 😊"

    elif score < 0:
        return "NEGATIVE 😞"

    else:
        return "NEUTRAL 😐"
