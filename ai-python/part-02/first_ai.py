# first_ai.py: your first AI program, from Google's Gemini quickstart (checked 2026-12-05).
# Before you run it: pip install -U google-genai, and your key saved as GEMINI_API_KEY.
# Free tier: Google may use what you send, so never type anything personal or private.
from google import genai

client = genai.Client()  # takes your key from the GEMINI_API_KEY environment variable

question = input("Ask Gemini a question: ")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",  # the model name from Google's quickstart
    input=question,
)

print("Gemini says:", interaction.output_text)
