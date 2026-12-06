# Claude build prompt: Claude Code with Ollama: Run It on a Local Model

Part 1 of the Claude Code with Other Models series. Copy everything below the line into Claude Code.

What it builds: the env block for your user settings file that points Claude Code at a local Ollama (Ollama's three values), merged into the file only after you say yes, with a backup first.
What you need: Claude Code installed and working (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o), and Ollama from ollama.com.
Safety: it changes one file, your user settings file, and nothing else; it never prints a key or token it finds; it installs and runs nothing. After it, the model behind Claude Code is not Claude: Anthropic doesn't support routing Claude Code to non-Claude models through any gateway.
Use this if Claude Code already runs for you (on Claude, before you switch). Paste it into Claude Code. It shows you the Ollama block for your user settings file, merges it in only after your yes, and changes nothing else. Written from Ollama's and Anthropic's docs, checked 2026-12-06. Nothing here was run for the video.

---

Goal: point Claude Code at a local Ollama by adding Ollama's three values to the env block of my user settings file.
Steps, in order:
1. Find my user settings file: ~/.claude/settings.json on a Mac or Linux, %USERPROFILE%\.claude\settings.json on Windows. Tell me the full path and whether it exists.
2. If it exists, show me its current env block, if any. If that block already sets ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN or ANTHROPIC_API_KEY, list those lines and stop: I'll decide what to remove. Never print the value of any key or token you find; show only the variable names.
3. Show me the exact file you plan to write, with these three values added to the env block and everything else in the file unchanged, and wait for my yes:
   "ANTHROPIC_BASE_URL": "http://localhost:11434"
   "ANTHROPIC_AUTH_TOKEN": "ollama"
   "ANTHROPIC_API_KEY": ""
4. After my yes, save a copy of the old file next to it as settings.json.bak, write the new file, and check it still parses as JSON.
5. Tell me the next steps: install Ollama from ollama.com if I haven't; pick a model that supports tools (Ollama's list: ollama.com/search?c=tools); set the context length to 64k or more in the Ollama app's settings; quit Claude Code and start it again with claude --model qwen3.5 (or another tool model); then type /status and check the Anthropic base URL line shows http://localhost:11434.
6. Tell me how to undo it: delete those three lines from the env block (or restore settings.json.bak), restart Claude Code, and check /status again.
Safety: change nothing but that one file. Don't touch any code folder's .claude/settings.json, don't install or download anything, don't run ollama or any network command, and don't commit anything. The model behind Claude Code after this is not Claude: Anthropic doesn't support routing Claude Code to non-Claude models through any gateway.
Output: the file you wrote, with the backup's path, and the three things I do next.
