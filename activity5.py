
from samples import LANGUAGE_WORDS, CASE_FILES


# Find the language
def detect_language(message):

    words = message.lower().split()

    best_language = "Unknown"
    highest_score = 0

    for language in LANGUAGE_WORDS:

        score = 0

        for word in words:
            word = word.strip(".,!?;:।")

            if word in LANGUAGE_WORDS[language]:
                score += 1

        if score > highest_score:
            highest_score = score
            best_language = language

    return best_language


# Guessing game
def play_game():

    points = 0

    for message, answer in CASE_FILES:

        print("\nMessage:", message)

        guess = input("Guess the language: ").strip().title()

        if guess == answer:
            print("Correct!")
            points += 1
        else:
            print("Correct answer:", answer)

        print("Detective says:", detect_language(message))

    print("\nYour score:", points, "/", len(CASE_FILES))


# Ask your own question
def ask_detective():

    while True:

        message = input("\nEnter a message (or quit): ")

        if message.lower() == "quit":
            break

        print("Language:", detect_language(message))


# Start the program
if __name__ == "__main__":
    print("WELCOME TO LANGUAGE DETECTIVE!")

    play_game()
    ask_detective()
