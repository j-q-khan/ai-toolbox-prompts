# Build prompt: Qwen vs Claude on your own prompts (Qwen 4: Local vs Cloud, Part 6)

Paste this into Claude Code or another assistant that can run commands, in the folder with `promptfooconfig.yaml` and `.env.example`. It checks your setup without changing anything, never asks for or prints your key, and runs nothing that costs money until you say yes.

```
Use this in Claude Code or any A.I. assistant that can run commands on my computer. Help me compare Qwen, Claude and Gemma on my own prompts with promptfoo, using promptfooconfig.yaml and .env.example in this folder. Written from promptfoo's and OpenRouter's docs, checked 2026-12-11. Nothing here was run for the video.

Steps, in order:
1. Read-only: check that Node.js is installed (node --version). promptfoo's package.json asks for Node 22.22.2 or newer in the 22 line, 24.15.0 or newer in the 24 line, or 26 and up. If it's missing or older, tell me where to get it (https://nodejs.org) and stop. Don't install anything without asking.
2. Show me promptfooconfig.yaml and explain in plain words what it does: the same prompts go to Qwen4-Max, Qwen4-35B-A3B, Claude Opus 5.5 and Gemma 4 31B through OpenRouter, with max_tokens capped, and each test has a check that marks the answer pass or fail.
3. Help me set my key WITHOUT seeing it: copy .env.example to a new file called .env in this folder yourself (it holds only the placeholder). Then tell me to open .env in Notepad or TextEdit and replace YOUR_OPENROUTER_KEY with a fresh key from openrouter.ai. On Windows, when saving in Notepad, set the box called Save as type to All files, or it saves as .env.txt and promptfoo won't find the key. On a Mac, Finder hides files whose names start with a dot: press Command, Shift and the full stop key to show them, and in TextEdit choose Format, then Make Plain Text. Never ask me to paste my key into the chat, never print it, and never write it into any other file. Then check only that .env exists and that OPENROUTER_API_KEY in it is no longer the placeholder: print "set" or "not set", nothing else. If this folder is a git repository, check that .env is listed in .gitignore and offer to add it.
4. Ask me which prompts I want to test. Replace the two sample tests with mine only after I say yes, keeping each test's assert check (ask me what word each answer must contain). Keep two or three tests to start, because every run bills my OpenRouter key per token.
5. Before any run, remind me it spends real credits, and wait for my yes. Then run npx promptfoo@latest eval in this folder. If a model ID fails, tell me to check it at https://openrouter.ai/models (the IDs were checked on 2026-12-11) and don't guess a new one.
6. After the run, run npx promptfoo@latest view and tell me it opens the results in my browser, one column per model, with pass or fail on each answer.
7. Tell me the prices as checked on 2026-12-11, per million tokens (send / writes), and whose they are: Qwen4-Max $1.50 / $4.50 (Qwen Cloud); Claude Opus 5.5 $4 / $20 (Anthropic); OpenRouter shows its own per-model prices at https://openrouter.ai/models. Say these can change.
8. If I'd like the open models at home instead, point me to Ollama (https://github.com/ollama/ollama) and promptfoo's Ollama provider (https://www.promptfoo.dev/docs/providers/ollama/), and don't download a model without asking: Qwen 4 in Ollama is a 36-37 GB download.
Safety: never print, store, upload or repeat my API key. Don't change any file except promptfooconfig.yaml (only with my yes) and .gitignore (only with my yes). Don't run an eval without my yes.
Output: what you checked, my results summary from the run (pass or fail per model per test), and the one thing I should try next.
```
