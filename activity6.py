
import random
from pathlib import Path

BOOKS = {
    "alice": "books/alice.txt",
    "sherlock": "books/sherlock.txt"
}


# Read words from a book
def load_words(path):

    text = (Path(__file__).parent / path).read_text(encoding="utf-8", errors="replace")

    text = text.lower()

    words = text.split()

    clean_words = []

    for word in words:

        word = word.strip(".,!?;:'\"()")

        if word.isalpha():
            clean_words.append(word)

    return clean_words


# Learn which word comes after another word
def build_model(words):

    model = {}

    for i in range(len(words) - 1):

        first = words[i]
        second = words[i + 1]

        if first not in model:
            model[first] = []

        model[first].append(second)

    return model


# Find the next word
def suggest(model, typed):

    if len(typed) == 0:
        return []

    last_word = typed[-1]

    if last_word in model:

        choices = model[last_word]

        common_words = []

        for word in choices:

            if word not in common_words:
                common_words.append(word)

        return common_words[:3]

    return []


# Write a sentence
def generate(model, start, length=10, mode="random"):

    words = start.lower().split()

    for i in range(length):

        choices = suggest(model, words)

        if len(choices) == 0:
            break

        if mode == "greedy":
            next_word = choices[0]

        else:
            next_word = random.choice(choices)

        words.append(next_word)

    return " ".join(words)


# Keyboard game
def keyboard(model):

    words = []

    print("\nType a word or choose 1, 2 or 3.")
    print("Press Enter to finish.")

    while True:

        print("\nYour sentence:", " ".join(words))

        choices = suggest(model, words)

        for i in range(len(choices)):
            print(i + 1, choices[i])

        answer = input("Your choice: ")

        if answer == "":
            break

        if answer in ["1", "2", "3"]:

            number = int(answer) - 1

            if number < len(choices):
                words.append(choices[number])

        else:
            words.extend(answer.lower().split())

    print("\nYour sentence:", " ".join(words))


# Main program
if __name__ == "__main__":

    models = {}

    # Read both books
    for author in BOOKS:

        words = load_words(BOOKS[author])

        models[author] = build_model(words)

        print(author, "book is ready!")

    # Choose a book
    author = input("\nChoose alice or sherlock: ").lower()

    if author not in models:
        author = "alice"

    # Write a sentence
    print("\nGreedy sentence:")
    print(generate(models[author], "the", mode="greedy"))

    print("\nRandom sentence:")
    print(generate(models[author], "the", mode="random"))

    # Start keyboard
    keyboard(models[author])
