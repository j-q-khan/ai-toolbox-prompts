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
