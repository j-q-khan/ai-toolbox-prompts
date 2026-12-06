# Claude Code with Ollama: checklist (facts checked 2026-12-06)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] Ollama installed from ollama.com.
- [ ] With this setup the model is not Claude. Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway"; the method is from Ollama's docs.
- [ ] A test folder with dummy code: no passwords, no keys, nothing private.

## The quick way
- [ ] In PowerShell (Windows) or Terminal (Mac), type: ollama launch claude
- [ ] Pick a model in the menu. Names ending in :cloud run on Ollama's servers; the rest run on your computer.
- [ ] If Claude Code asks whether you trust the folder, choose yes.

## By hand
- [ ] Mac: paste Ollama's three lines from ollama-terminal-lines.txt into Terminal, then type: claude --model qwen3.5
- [ ] Windows: open %USERPROFILE%\.claude\settings.json in Notepad and add the three lines from settings-env-block.json to its env block (keep the rest of the file). Mac: the same file is ~/.claude/settings.json; in TextEdit, turn off Smart Quotes (Edit, then Substitutions) so the quote marks stay straight.
- [ ] Then start Claude Code with: claude --model qwen3.5
- [ ] Type /status. The Anthropic base URL line should show http://localhost:11434.
- [ ] No change? A value in a settings file beats the same one set in the terminal. Remove any old ANTHROPIC_ lines from another provider first.
- [ ] A start-up warning naming two credential sources: you're also logged in to Claude. Anthropic's fix: type /logout so only the Ollama values are used, and log in again later to go back.
- [ ] The block in your user settings file sends every Claude Code session, in every folder, to Ollama until you take it out.

## The model and the context window
- [ ] Pick a model that supports tools: https://ollama.com/search?c=tools (qwen3.5's page carried the tools label on 2026-12-06).
- [ ] Coding tools need a context window of 64000 tokens or more. Ollama's default is 4k on a graphics card with under 24 GiB of memory.
- [ ] Set it with the Context length slider in the Ollama app's settings, or quit the app and start the server with OLLAMA_CONTEXT_LENGTH=64000 ollama serve.
- [ ] Check with ollama ps in a second terminal window: CONTEXT 64000 or more, PROCESSOR 100% GPU.
- [ ] A bigger context needs more memory. If it spills to the CPU, try a smaller model.

## Cloud models
- [ ] Names ending in :cloud run on Ollama's servers, with no download and their full context length by default. Your prompts and files go there.
- [ ] "Choose a cloud model that supports tools." "Hosted WebSearch and advanced tool controls are not fully supported."
- [ ] Direct to ollama.com without installing Ollama: a key from your Ollama account in OLLAMA_API_KEY. Terminal may keep a history of what you type, key included.
- [ ] To keep the key, put the key itself (not $OLLAMA_API_KEY) in your user settings file's env block, with ANTHROPIC_BASE_URL https://ollama.com and ANTHROPIC_API_KEY empty. Never in a code folder's .claude/settings.json (that file gets committed and shared).

## Switch back to Claude
- [ ] Terminal way: quit that terminal window; the variables go with it.
- [ ] Settings way: delete the three lines from the env block and restart Claude Code.
- [ ] Type /status: the Anthropic base URL line is gone.

Sources: docs.ollama.com/integrations/claude-code ; docs.ollama.com/context-length ; docs.ollama.com/api/anthropic-compatibility ; code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect
