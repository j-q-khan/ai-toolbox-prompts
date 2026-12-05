# Full code: AI Python for Beginners: Your First AI Program in 15 Lines, Free

Written from the makers' official docs (checked 2026-12-05), not run for this video.

### 1. first_ai.py
```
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
```

### 2. requirements.txt
```
# requirements.txt for first_ai.py (checked 2026-12-05). Install with: pip install -r requirements.txt
google-genai>=3.7.0
```

### 3. setup-steps.md
```
# Your first AI program: setup steps for Windows and Mac (facts checked 2026-12-05)

To keep a copy: in VS Code, choose File, New File, paste this in, and save it as setup-steps.md. Written from Google's, Microsoft's and Python's own docs; not run for the video.

## 1. Python and VS Code
- [ ] Python 3.11 or newer and VS Code with Microsoft's Python extension (AI Python, Part 1 shows both)

## 2. A free key for the Gemini API, kept out of your code
- [ ] Go to https://aistudio.google.com/apikey and sign in with your Google account
- [ ] New users get a key made for them: copy it from the API keys page (or click Create API key and follow the dialog)
- [ ] Treat it like a password: never paste it into your code, a chat or a screenshot
- [ ] Windows: search for "Environment Variables" in the Windows search bar, click Environment Variables, under User variables click New..., name GEMINI_API_KEY, value your key, OK
- [ ] Mac: open Terminal, type: touch ~/.zshrc && open ~/.zshrc
      add this line at the end, with your key in place of YOUR_API_KEY, and save:
      export GEMINI_API_KEY=YOUR_API_KEY
      then type: source ~/.zshrc
- [ ] If VS Code was open, shut every VS Code window and start it again: Microsoft says VS Code keeps the environment variables it started with
- [ ] GOOGLE_API_KEY set too, from an older tutorial? Google says it takes precedence over GEMINI_API_KEY, so delete it or give it the same key
- [ ] Free tier: Google uses what you send to improve its products, and human reviewers may see it. Never send anything personal or private.

## 3. A folder and a virtual environment (VS Code)
- [ ] File, Open Folder, pick an empty folder
- [ ] Python icon on the left, Environment Managers, the + button (Quick Create makes .venv and selects it)
- [ ] Terminal, New Terminal (VS Code switches the environment on in its terminals)
- [ ] python --version   (3.11 or newer; inside the environment, python works on Windows and Mac)

## 4. Install Google's package
- [ ] pip install -U google-genai
- [ ] Or, with requirements.txt in the folder: pip install -r requirements.txt

## 5. The program
- [ ] File, New File, save it as first_ai.py in your folder, and type or paste the 15 lines
- [ ] The play button at the top right of the editor (Run Python File)
- [ ] Type a question in the terminal panel and press Enter

## The three common mistakes
- [ ] The old package google-generativeai: its support "ended permanently on November 30, 2025". Use google-genai and from google import genai.
- [ ] Python older than 3.11: the current google-genai needs 3.11 or newer. Check with python --version.
- [ ] The key pasted into the code: take it out, keep it in GEMINI_API_KEY, open a new terminal.
- [ ] Key made before May 28, 2026? Google says "The Gemini API rejects requests from unrestricted standard keys": secure it in AI Studio, or make a new key there.
- [ ] Older tutorials call client.models.generate_content(): Google calls that "the legacy API" (still supported). New code uses client.interactions.create().

## No VS Code? The terminal-only route (from Python's venv docs)
- [ ] In a terminal, in your folder: python -m venv .venv   (Mac: python3 -m venv .venv)
- [ ] Switch it on. Windows PowerShell: .venv\Scripts\Activate.ps1   Mac: source .venv/bin/activate
- [ ] PowerShell refuses to run Activate.ps1? Python's docs give this line, typed once:
      Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
- [ ] Then steps 4 and 5, and run it with: python first_ai.py

Sources: aistudio.google.com/docs (Getting started; API keys; Pricing; Terms; Rate limits), pypi.org/project/google-genai, pypi.org/project/google-generativeai, code.visualstudio.com/docs/python/environments, docs.python.org/3/library/venv.html
```
