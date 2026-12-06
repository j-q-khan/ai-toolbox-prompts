# Full code: Codex with Ollama, LM Studio or OpenRouter (Codex With, Part 3)

Written from the makers' official docs (checked 2026-12-06), not run for this video.

### 1. ollama-launch.config.toml
```toml
# ollama-launch.config.toml: Codex on Ollama, as a profile (facts checked 2026-12-06)
# From Ollama's page, docs.ollama.com/integrations/codex ("Profile-based setup").
# If you use "ollama launch codex", you don't need this file: Ollama manages its own
# Codex profile, and "ollama launch codex --restore" removes the launch profile. If a file
# with this name already exists, back it up instead of overwriting it.
# Needs: Ollama 0.13.4 or newer (Codex checks), the model pulled first
# (ollama pull gpt-oss:20b, a 14GB download), and the context slider in Ollama's
# settings at 64k or more ("Use a context window of at least 64k tokens for Codex.").
# To keep a copy: save this file as ollama-launch.config.toml in the .codex folder in
# your home folder (Windows: C:\Users\YOU\.codex\, Mac and Linux: ~/.codex/).
# Start it from a terminal:   codex --profile ollama-launch
# Ollama's own example also sets model_catalog_json to a catalog file that
# "ollama launch codex" makes; without it, Codex may show a model warning.

model = "gpt-oss:20b"
model_provider = "ollama-launch"

# Web search through this profile is run by Ollama's service and needs "ollama signin".
# To turn web search off in every session with this profile, remove the # from the next line (or start with
# codex --profile ollama-launch -c 'web_search="disabled"').
# web_search = "disabled"

[model_providers.ollama-launch]
name = "Ollama"
base_url = "http://localhost:11434/v1/"
wire_api = "responses"
```

### 2. lmstudio.config.toml
```toml
# lmstudio.config.toml: Codex on LM Studio, as a profile (facts checked 2026-12-06)
# From Codex's docs (OSS mode) and LM Studio's page, lmstudio.ai/docs/integrations/codex.
# Before you start: LM Studio running as a server (default port 1234), from the app or:
#   lms server start --port 1234
# Give the model more than about 25k context in LM Studio
# ("Tools like Codex can consume a lot of context.").
# To keep a copy: save this file as lmstudio.config.toml in the .codex folder in your
# home folder (Windows: C:\Users\YOU\.codex\, Mac and Linux: ~/.codex/).
# Start it from a terminal:   codex --oss --profile lmstudio
# (the same as: codex --oss --local-provider lmstudio)
# With no model named, Codex downloads and uses openai/gpt-oss-20b in LM Studio.
# Another model you have in LM Studio:   codex --oss --profile lmstudio -m MODEL-NAME

oss_provider = "lmstudio"
```

### 3. openrouter.config.toml
```toml
# openrouter.config.toml: Codex on OpenRouter (facts checked 2026-12-06)
# From OpenRouter's Codex pages: openrouter.ai/docs/cookbook/coding-agents/codex-cli
# and .../codex-desktop. Needs an OpenRouter account and key (OpenRouter Tutorial:
# https://youtu.be/0FacZxWOMUE). Never paste the key into this file.
# 1. Put the key in the OPENROUTER_API_KEY environment variable first (switch-models.md
#    has the lines), then quit Codex completely and open it again.
# 2a. Terminal: save this file as openrouter.config.toml in the .codex folder in your
#     home folder, then start Codex with:   codex --profile openrouter
# 2b. ChatGPT desktop app: the docs describe profiles for the terminal, so put these
#     lines in config.toml itself (OpenRouter: model_providers are "only honored in the
#     user-level ~/.codex/config.toml"). Back config.toml up first. The model_provider
#     and model lines go at the very TOP, above the first line in [square brackets],
#     replacing any model line already there; the two blocks go at the end.
#     Then every Codex session (desktop app, terminal and editor) uses OpenRouter,
#     until you remove those lines.
# Your prompts go through OpenRouter, which "can fail over to another" provider.

model_provider = "openrouter"
# Any model name from openrouter.ai/models. OpenRouter's own examples; the first is
# still OpenAI's model (through OpenRouter), so swap in another company's model name:
model = "~openai/gpt-sol-latest"
# model = "~anthropic/claude-sonnet-latest"

[model_providers.openrouter]
name = "openrouter"
base_url = "https://openrouter.ai/api/v1"

# The sign-in block: Codex runs this command to get your key from the variable.
[model_providers.openrouter.auth]
# Mac and Linux:
command = "sh"
args = ["-c", "echo $OPENROUTER_API_KEY"]
# Windows: put a # in front of the two lines above, and remove the # from these two:
# command = "powershell"
# args = ["-NoProfile", "-Command", "Write-Output $env:OPENROUTER_API_KEY"]
```

### 4. switch-models.md
```markdown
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
```
