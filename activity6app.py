import gradio as gr
import activity6 as kb

models = {}

for author in kb.BOOKS:
    words = kb.load_words(kb.BOOKS[author])
    models[author] = kb.build_model(words)


def predict(text, author):
    words = text.lower().split()
    model = models[author]

    if text and not text.endswith(" "):
        last = words[-1]
        suggestions = [w for w in model if w.startswith(last)]
        return {w: 1 for w in suggestions[:5]}

    return {w: 1 for w in kb.suggest(model, words)}


def write(text, author, mode):
    return kb.generate(models[author], text or "the", 15, mode.lower())


with gr.Blocks() as demo:

    gr.Markdown("# Keyboard Predictor")

    author = gr.Radio(["alice", "sherlock"], value="alice")
    text = gr.Textbox(value="the ", label="Type here")
    result = gr.Label(label="Suggestions")
    mode = gr.Radio(["Greedy", "Random"], value="Greedy")
    button = gr.Button("Write a sentence")
    story = gr.Textbox(label="Your sentence")

    text.change(predict, [text, author], result)
    author.change(predict, [text, author], result)
    button.click(write, [text, author, mode], story)
    demo.load(predict, [text, author], result)

demo.launch()