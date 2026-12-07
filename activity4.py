
from articles import ARTICLES

# Convert text into simple words
def tokenize(text):
    text = text.lower()

    for mark in ".,!?;:'":
        text = text.replace(mark, "")

    return text.split()


# Search for words in articles
def search(query):
    query_words = tokenize(query)
    results = []

    for title, text in ARTICLES:

        article_words = tokenize(title + " " + text)
        score = 0

        for word in query_words:
            score = score + article_words.count(word)

        if score > 0:
            results.append((title, score, text))

    # Show articles with the highest score first
    results.sort(key=lambda item: item[1], reverse=True)

    return results


# Run the search without Gradio
if __name__ == "__main__":

    print("WELCOME TO MINI SEARCH ENGINE")

    while True:
        query = input("\nWhat do you want to search? ")

        if query.lower() == "quit":
            print("Thank you for searching!")
            break

        results = search(query)

        if len(results) == 0:
            print("No articles found.")

        else:
            for title, score, text in results[:5]:
                print("\nArticle:", title)
                print("Score:", score)
                print(text)
