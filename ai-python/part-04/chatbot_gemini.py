# chatbot_gemini.py: a chatbot with a web page, on Gemini's free tier.
# Checked 2026-12-05. Before you run it: pip install -U gradio google-genai,
# and your key saved as GEMINI_API_KEY (AI Python, Part 2).
# Free tier: Google may use what you send, so never type anything
# personal or private.
import gradio as gr
from google import genai

# The client takes your key from the GEMINI_API_KEY environment variable.
client = genai.Client()
last = {"id": None}  # the name tag of Gemini's last reply


def reply(message, history):
    if history and last["id"]:  # the chat has already started
        interaction = client.interactions.create(
            model="gemini-4-hydrogen",  # from Google's quickstart
            input=message,
            previous_interaction_id=last["id"],
        )
    else:  # a fresh page, so start a new chat
        interaction = client.interactions.create(
            model="gemini-4-hydrogen",
            input=message,
        )
    last["id"] = interaction.id
    return interaction.output_text


gr.ChatInterface(fn=reply).launch(inbrowser=True)
