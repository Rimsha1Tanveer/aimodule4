
# Language Detective Web App

import gradio as gr
from activity5 import detect_language


# Check the message
def investigate(message):

    if message.strip() == "":
        return "Please enter a message!"

    language = detect_language(message)

    return "The language is: " + language


# Create the website
with gr.Blocks() as demo:

    gr.Markdown("# Language Detective")
    gr.Markdown("Enter a message and find its language!")

    message = gr.Textbox(label="Enter your message")

    button = gr.Button("Detect Language")

    result = gr.Textbox(label="Detective Result")

    button.click(investigate, message, result)


# Run the website
demo.launch()
