# Codex on other models: the cheat sheet (facts checked 2026-12-06)

To keep a copy: in any text editor, make a new file, paste this in, and save it as switch-models.md.
Codex 0.174.0 was the latest release when checked. Profile files live in the .codex folder in your
home folder (Windows: C:\Users\YOU\.codex\, Mac and Linux: ~/.codex/), next to config.toml.

## Ollama (on your computer)
- [ ] Ollama installed (first run: https://youtu.be/Lv9T3V12oI4). Codex checks for 0.13.4 or newer.
- [ ] Context slider in Ollama's settings at 64k or more ("at least 64k tokens for Codex")
- [ ] Quickest: ollama launch codex   (undo: ollama launch codex --restore)
- [ ] Or the profile: codex --profile ollama-launch   (ollama-launch.config.toml)
- [ ] Inside Codex after ollama launch codex: /model swaps between downloaded models
- [ ] Web search off for a session: codex --profile ollama-launch -c 'web_search="disabled"'
- [ ] ChatGPT desktop app: Ollama app, Apps, ChatGPT (Desktop) On (Ollama v0.34.0 or newer)

## LM Studio (on your computer)
- [ ] Server on: lms server start --port 1234   (or from the app)
- [ ] More than about 25k context for the model
- [ ] codex --oss --profile lmstudio   (or: codex --oss --local-provider lmstudio)

## OpenRouter (other companies' models)
- [ ] Key from your OpenRouter account (https://youtu.be/0FacZxWOMUE). Never in a file.
- [ ] Windows: setx OPENROUTER_API_KEY "YOUR_OPENROUTER_KEY"
- [ ] Mac terminal: add export OPENROUTER_API_KEY="YOUR_OPENROUTER_KEY" to ~/.zshrc
- [ ] Mac desktop app: launchctl setenv OPENROUTER_API_KEY "YOUR_OPENROUTER_KEY"   (lost at logout or restart)
- [ ] Quit Codex completely and open it again
- [ ] Terminal: codex --profile openrouter   (openrouter.config.toml)
- [ ] Desktop app: the lines go in config.toml itself (top lines at the very top); then every Codex session uses OpenRouter until you remove them
- [ ] In Codex: /status shows the model you picked

## Check it
- [ ] /status inside Codex: the active model
- [ ] ollama ps: the CONTEXT column (64000 or more for Codex)

## Won't start
- [ ] Remove wire_api = "chat" ("responses" is the only supported value)
- [ ] Remove old [profiles.NAME] blocks from config.toml (ignored since Codex 0.134.0); use NAME.config.toml files
- [ ] "Unknown model" with OpenRouter: use the sign-in (auth) block, not a plain env_key line

## Still needs OpenAI or the internet
- [ ] Codex cloud: needs a ChatGPT sign-in
- [ ] Web search through Ollama's profile: run by Ollama's service, needs ollama signin
- [ ] No page says how well a local model drives the Blender or Unity add-ons: try a test copy first

Sources: learn.chatgpt.com (Advanced configuration, Configuration reference, Models, Authentication), docs.ollama.com (Codex CLI, ChatGPT Desktop, Context length), ollama.com/library/gpt-oss, lmstudio.ai/docs/integrations/codex, openrouter.ai/docs/cookbook/coding-agents (codex-cli, codex-desktop)
