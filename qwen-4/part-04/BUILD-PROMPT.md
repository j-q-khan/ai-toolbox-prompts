# Build prompt: Qwen Code with Qwen 4 through Ollama (Qwen 4: Local vs Cloud, Part 4)

Paste everything below the line into Claude Code, Qwen Code or another assistant that can run commands, started in this folder (it reads settings.json from here). It checks Node, Qwen Code and Ollama without changing anything, shows you the settings file before writing it, and asks before every change. Written from Qwen Code's and Ollama's docs, checked 2026-12-11; not run.

---

Use this in an A.I. assistant that can run commands on my computer. Help me set up Qwen Code with Qwen 4 running in Ollama on this computer. Written from Qwen Code's and Ollama's docs, checked 2026-12-11. Nothing here was run for the video.

Steps, in order:
1. Read-only: run node -v, npm -v, qwen --version (if it exists), ollama --version and ollama list. Tell me what you found. Qwen Code's npm install needs Node.js 22 or newer.
2. If Node is older than 22 or missing, tell me to install the current version from https://nodejs.org/en/download myself. Don't install it for me.
3. If qwen is missing, show me Qwen Code's install line, npm install -g @qwen-code/qwen-code@latest, and ask before running it. Never use sudo.
4. If ollama list has no qwen4, tell me Ollama's line, ollama run qwen4, and that Ollama lists its download at 36GB - 37GB, so I should check my free disk space and memory first. Ask before running it.
5. Tell me the full path of my Qwen Code user settings file: ~/.qwen/settings.json (on Windows, the .qwen folder in my user folder, C:\Users\MY-NAME\.qwen\settings.json). If it exists, show me what's in it now, hiding any value that looks like a key.
6. Show me the exact file you plan to write, from the settings.json in this folder, and wait for my yes. If my file already has modelProviders, env, security or model sections, merge the qwen4 entry in and keep everything else; show me the merged file first.
7. After my yes, write the file and check it's valid JSON.
8. Tell me to raise Ollama's context before the first run, because Ollama's docs say coding tools "should be set to at least 64000 tokens" and it starts at 4k on graphics cards with under 24 GiB: the slider in the Ollama app's settings, or OLLAMA_CONTEXT_LENGTH=64000 ollama serve. Then ollama ps shows the context and whether the model fits on the graphics card.
9. Tell me to open a new terminal in my code's folder and type qwen; it should start on qwen4 with no sign-in. If it says it can't connect, check that Ollama is running (ollama list answers) and the link is http://localhost:11434/v1.
10. Tell me how to undo it: delete the qwen4 entry (or restore the copy you showed me in step 5) and run /auth inside Qwen Code to pick another option.
Safety: change nothing but that one file, and only after my yes. Never ask for, print or store an API key; the "ollama" value is a placeholder Ollama ignores. Don't commit anything.
Output: what you checked, the file you wrote, and the next thing I type.
