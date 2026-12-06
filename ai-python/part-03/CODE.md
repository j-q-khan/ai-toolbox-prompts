# Full code: Python for AI: The Python You Need First, and What to Skip

Python's standard library only: no packages, no key, no internet. Run for this video on 2026-12-05 with no key set.

### 1. python_for_ai_basics.py
```
# python_for_ai_basics.py: the six Python ideas behind an AI program (checked 2026-12-05).
# Plain Python 3.11 or newer: no packages, no key, no internet. Nothing is sent anywhere.
# Run it with: python python_for_ai_basics.py   (Mac, outside a virtual environment: python3)

# 1. Variables and strings: a prompt is text kept under a name
topic = "a test bakery"
prompt = f"Give me three names for {topic}."
print(prompt)

# 2. Lists and dictionaries: the messages you send, and a reply that arrives as JSON text
import json
messages = [{"role": "user", "content": prompt}]
raw = '{"role": "assistant", "content": "Rise and Shine"}'
reply = json.loads(raw)
print(reply["content"])

# 3. Functions: a named job you can run again
def make_prompt(topic):
    return f"Give me three names for {topic}."

print(make_prompt("a flower shop"))

# 4. Loops: the same job for every item in a list
shops = ["a cafe", "a bike shop"]
for shop in shops:
    print(make_prompt(shop))

# 5. pip and virtual environments: typed in the terminal, not in this file
#    python -m venv .venv           # Mac: python3 -m venv .venv
#    .venv\Scripts\Activate.ps1     # Windows PowerShell
#    source .venv/bin/activate      # Mac
#    pip install google-genai
#    Safer: python -m pip install google-genai   (pip for the Python you're running)

# 6. Keys from the environment: never typed into the code, never printed
import os
key = os.environ.get("GEMINI_API_KEY")
print("Key found:", key is not None)

# The common mistake: one dictionary where a list of messages belongs
#    messages = {"role": "user", "content": prompt}     # wrong: no square brackets
#    messages = [{"role": "user", "content": prompt}]   # right: a list of dictionaries
```
