# Full code: AI Python Projects for Beginners: A Chatbot, a Private Local Helper and an Agent With a Tool

Written from the makers' official docs (checked 2026-12-05), not run for this video.

### 1. chatbot_gemini.py
```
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
```

### 2. chatbot_local.py
```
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
```

### 3. agent_tool.py
```
# agent_tool.py: an agent with one made-up tool, on your own computer.
# Checked 2026-12-05. Before you run it: the Ollama app installed and
# running, ollama pull gemma4, and pip install -U ollama.
# The price list is made up for practice: no real shop, no real prices.
from ollama import chat

# Test Bakery's made-up price list
PRICES = {"coffee": "$2.50", "croissant": "$3.00", "bagel": "$1.75"}


def get_price(item: str) -> str:
    """Look up the price of one item on Test Bakery's price list.

    Args:
      item: The name of the item, for example coffee
    """
    return PRICES.get(item.strip().lower(), "not on the price list")


question = input("Ask the bakery agent: ")
messages = [{"role": "user", "content": question}]

# 1. Send the question with the tool. The model may ask to use it.
response = chat("gemma4", messages=messages, tools=[get_price])
messages.append(response.message)

# 2. Your code runs the tool, and 3. adds the result to the messages.
for call in response.message.tool_calls or []:
    if call.function.name == "get_price":
        result = get_price(**call.function.arguments)
        messages.append({"role": "tool", "content": str(result),
                         "tool_name": call.function.name})

# 4. Send it all back for the final answer (when a tool was used).
if response.message.tool_calls:
    response = chat("gemma4", messages=messages, tools=[get_price])

print("Agent says:", response.message.content)
```

### 4. requirements.txt
```
# requirements.txt for AI Python Part 4 (checked 2026-12-05). Install with: pip install -r requirements.txt
gradio>=6.33.0
google-genai>=3.7.0
ollama>=0.6.5
```

### 5. setup-steps.md
```
# AI Python projects: setup steps for Windows and Mac (facts checked 2026-12-05)

To keep a copy: in VS Code, choose File, New File, paste this in, and save it as setup-steps.md. Written from Gradio's, Google's, Ollama's and Microsoft's own docs; not run for the video. Use made-up data only.

## 0. Before you start (AI Python Part 2)
- [ ] A folder open in VS Code with a virtual environment (.venv) selected, Python 3.11 or newer
- [ ] Your free Gemini key saved as GEMINI_API_KEY (Part 2's setup steps), never in your code

## 1. A chatbot with a web page, on Gemini's free tier
- [ ] In the VS Code terminal: pip install -U gradio google-genai   (or: pip install -r requirements.txt for all three builds)
- [ ] File, New File, save it as chatbot_gemini.py, type or paste the code
- [ ] Run it with the play button (or type: python chatbot_gemini.py)
- [ ] The page opens in a new browser tab (that's what inbrowser=True asks Gradio to do). If no tab opens, go to http://localhost:7860 in your browser
- [ ] Stop it: click in the terminal and press Ctrl+C. Stop this chatbot before you run the private one, so the tab you type in is the right one
- [ ] Free tier: Google uses what you send to improve its products, and human reviewers may see it. Never send anything personal or private.
- [ ] One person at a time: the chat memory (the last dictionary) is shared by every browser tab
- [ ] To start over, clear the chat: both chatbots start a new chat when the page's chat is empty

## 2. Install Ollama and a small model
- [ ] Needs: Windows 10 22H2 or newer, or macOS Sonoma (v14) or newer; on Windows at least 4GB for the app, plus room for models (gemma4 was listed at 6.6GB - 9.5GB)
- [ ] Windows: https://ollama.com/download, Download manually, run OllamaSetup.exe (no Administrator needed). Ollama then runs in the background.
- [ ] Mac: download Ollama.dmg, drag Ollama to Applications, start it, and allow it to set up its ollama command if it asks
- [ ] We skip the one-line install command on purpose: it runs a script straight from the internet
- [ ] No sign-in needed for local models. Don't use models whose names end in :cloud (they run on Ollama's servers)
- [ ] VS Code was open during the install? Shut every VS Code window and start it again
- [ ] In a new terminal: ollama pull gemma4   (wait until the download is done)
- [ ] Disk tight? Ollama's Settings show the Model location

## 3. The same chatbot, private
- [ ] pip install ollama -U
- [ ] File, New File, save it as chatbot_local.py, type or paste the code, run it
- [ ] An error instead of an answer? Ollama's prerequisites: the app installed and running, and the model pulled (ollama pull gemma4)

## 4. An agent with one made-up tool (mid level)
- [ ] File, New File, save it as agent_tool.py, type or paste the code, run it
- [ ] Ask it in the terminal, for example: How much is a croissant?
- [ ] The loop: your question and the tool go to the model, the model asks to use get_price, your code runs it, the result goes back, the model answers
- [ ] gemma4 lists "tools" on its Ollama page. If it doesn't call the tool, Ollama's own tool-calling example uses qwen3 (ollama pull qwen3, then change the model name in both chat lines)

## Bonus: stream the reply (chatbot_local_stream.py)
Gradio's docs: with yield, a function sends "partial responses, each replacing the previous ones". Ollama's docs: "Response streaming can be enabled by setting stream=True". Save this as chatbot_local_stream.py and run it like the others:

    import gradio as gr
    from ollama import chat

    messages = []  # the whole chat so far


    def reply(message, history):
        if not history:  # a fresh page, so start a new chat
            messages.clear()
        messages.append({"role": "user", "content": message})
        text = ""
        for chunk in chat(model="gemma4", messages=messages, stream=True):
            text += chunk.message.content or ""
            yield text  # the page shows the reply so far
        messages.append({"role": "assistant", "content": text})


    gr.ChatInterface(fn=reply).launch(inbrowser=True)

Sources: gradio.app/guides/creating-a-chatbot-fast, gradio.app/guides/quickstart, aistudio.google.com/docs (text-generation, terms, function-calling), docs.ollama.com (faq, windows, macos, quickstart, capabilities/tool-calling), ollama.com/download, ollama.com/library/gemma4, pypi.org/project/ollama, code.visualstudio.com/docs/terminal/advanced
```
