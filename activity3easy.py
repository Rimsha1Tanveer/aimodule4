
# Did You Mean? - Food Search
# Grade 4 Python Activity

# Our food menu
menu = [
    "pizza",
    "burger",
    "pasta",
    "biryani",
    "cake",
    "coffee",
    "noodles",
    "samosa",
    "momos",
    "sandwich"
]


# Find a food name
def search_food(word):

    word = word.lower()

    for food in menu:

        if word == food:
            return food

    # Check for simple spelling mistakes
    for food in menu:

        if word in food or food in word:
            return food

    return None


# Ask the user to enter a food name
if __name__ == "__main__":

    print("Welcome to Food Search!")

    while True:

        word = input("\nEnter a food name (or quit): ")

        if word.lower() == "quit":
            print("Goodbye!")
            break

        answer = search_food(word)

        if answer == None:
            print("Sorry! Food not found.")

        else:
            print("Did you mean:", answer, "?")
