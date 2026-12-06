# chatbot_local.py: the same chatbot, fully on your own computer.
# Checked 2026-12-05. Before you run it: the Ollama app installed and
# running, ollama pull gemma4, and pip install -U gradio ollama.
# Ollama: "We don't see your prompts or data when you run locally."
import gradio as gr
from ollama import chat

messages = []  # the whole chat so far, as in Ollama's own example


def reply(message, history):
    if not history:  # a fresh page, so start a new chat
        messages.clear()
    messages.append({"role": "user", "content": message})
    response = chat(model="gemma4", messages=messages)
    answer = response.message.content
    messages.append({"role": "assistant", "content": answer})
    return answer


gr.ChatInterface(fn=reply).launch(inbrowser=True)
