
import gradio as gr
from activity4 import search


# Search button function
def run_search(query):

    if query.strip() == "":
        return "Please enter a word to search."

    results = search(query)

    if len(results) == 0:
        return "No articles found. Try another word."

    answer = ""

    for title, score, text in results[:5]:

        answer = answer + f"## {title}\n"
        answer = answer + f"Score: {score}\n\n"
        answer = answer + text + "\n\n"

    return answer


# Create the webpage
with gr.Blocks() as app:

    gr.Markdown("# Mini Search Engine")
    gr.Markdown("Type a word and find articles!")

    search_box = gr.Textbox(
        label="Enter your search word",
        placeholder="Example: dinosaur"
    )

    search_button = gr.Button("Search")

    output = gr.Markdown()

    search_button.click(
        run_search,
        inputs=search_box,
        outputs=output
    )

    search_box.submit(
        run_search,
        inputs=search_box,
        outputs=output
    )

    gr.Examples(
        examples=[
            ["pizza"],
            ["moon"],
            ["dinosaur"],
            ["honey bees"],
            ["cricket"]
        ],
        inputs=search_box
    )


if __name__ == "__main__":
    app.launch()
