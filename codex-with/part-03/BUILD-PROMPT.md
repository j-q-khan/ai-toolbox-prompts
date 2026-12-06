# Claude build prompt: Codex with Ollama, LM Studio or OpenRouter (Codex With, Part 3)

Paste this into Claude Code or Codex, opened in an empty test folder, with approvals on so it stops and asks before each command (Claude Code: press Shift+Tab until the status bar says manual mode on; Codex: keep its default approvals). Written from Codex's docs and the Ollama, LM Studio and OpenRouter pages, checked 2026-12-06. Nothing here was run for the video.

Goal: set up Codex profiles so I can run Codex on Ollama, on LM Studio or on OpenRouter, one small profile file per route, explaining every step to someone who knows a terminal but not Codex's settings.
Rules: before every command or file change, show me exactly what you'll run or write, say in one plain sentence what it does, and wait for my yes. Never install, download or sign in to anything. Never ask me to paste my OpenRouter key into this chat, and never write a key into any file: the key lives only in the OPENROUTER_API_KEY environment variable, which I set myself. Back up every file before changing it. Explain any new word you use (profile, model provider, context window, environment variable, config.toml).
Steps, in order:
1. Tell me which operating system this is, then check what's there without changing anything: codex --version, ollama --version, whether LM Studio is installed, and whether the folder ~/.codex exists (Windows: C:/Users/YOU/.codex). Explain each answer. If Ollama is older than 0.13.4, tell me Codex needs 0.13.4 or newer and stop that route.
2. List the files in ~/.codex. If ollama-launch.config.toml, lmstudio.config.toml or openrouter.config.toml already exists, show it to me and ask before touching it. Note: if I use ollama launch codex, Ollama manages its own ollama-launch profile, so don't overwrite it; skip that file unless I say otherwise.
3. Ollama profile: offer to write ~/.codex/ollama-launch.config.toml with these lines, then explain each one:
   model = "gpt-oss:20b"
   model_provider = "ollama-launch"
   [model_providers.ollama-launch]
   name = "Ollama"
   base_url = "http://localhost:11434/v1/"
   wire_api = "responses"
   Remind me to raise Ollama's context slider to at least 64k, and that web search through this profile runs on Ollama's service.
4. LM Studio profile: offer to write ~/.codex/lmstudio.config.toml with the single line oss_provider = "lmstudio", and tell me to start LM Studio's server (lms server start --port 1234) and give the model more than about 25k context.
5. OpenRouter profile: offer to write ~/.codex/openrouter.config.toml with:
   model_provider = "openrouter"
   model = "~openai/gpt-sol-latest"
   [model_providers.openrouter]
   name = "openrouter"
   base_url = "https://openrouter.ai/api/v1"
   [model_providers.openrouter.auth]
   then, on Mac or Linux: command = "sh" and args = ["-c", "echo $OPENROUTER_API_KEY"]; on Windows: command = "powershell" and args = ["-NoProfile", "-Command", "Write-Output $env:OPENROUTER_API_KEY"].
   Then tell me, without running it, the line that sets the key on my system (Windows: setx OPENROUTER_API_KEY "YOUR_OPENROUTER_KEY"; Mac terminal: export in my shell profile; Mac desktop app: launchctl setenv, which is lost at logout), and that I must quit Codex completely afterwards.
6. If I use the ChatGPT desktop app: explain that the docs describe profiles for the terminal, so the OpenRouter lines would go in config.toml itself. Only if I ask, back up config.toml, then show me where the model_provider and model lines go (at the very top, above the first line in square brackets, replacing any model line already there) and where the two blocks go (at the end).
7. If config.toml has any [profiles.NAME] block or a wire_api = "chat" line, show it to me and explain that Codex 0.134.0 and later ignores [profiles] blocks and that "responses" is the only supported wire_api value. Change nothing without my yes.
8. Give me the three start commands: codex --profile ollama-launch, codex --oss --profile lmstudio, codex --profile openrouter, and tell me to type /status inside Codex to see which model is active.
Safety: don't change any other file, don't touch any section of config.toml except as asked in step 6 or 7, and don't run Codex, Ollama or LM Studio for me.
Output: a short summary of each file written, where the backups are, and the three start commands.
