
# Did You Mean? - Food Search App

import gradio as gr
import activity3easy as dym


# Search for food
def search(word):

    if word == "":
        return "Please enter a food name."

    answer = dym.search_food(word)

    if answer == None:
        return "Sorry! Food not found."

    else:
        return "Did you mean: " + answer + "?"


# Create the web page
with gr.Blocks() as app:

    gr.Markdown("# Did You Mean?")

    gr.Markdown("Type a food name to find it!")

    food = gr.Textbox(label="Enter food name")

    button = gr.Button("Search")

    result = gr.Textbox(label="Your Result")

    button.click(
        search,
        inputs=food,
        outputs=result
    )


# Run the app
app.launch()
