# Full code: 10 Open-Source Repos to Replace an AI Subscription



### which-repo-replaces-which.md (in the description's link; identical to `guide/ai-subscription-deals-2026-12-github/part-06/which-repo-replaces-which.md`)
```
# Which repo replaces which subscription

Ten open-source AI tools that can stand in for a paid AI subscription. Licence, maker, latest release and status checked on GitHub on 16 December 2026. Nothing here was installed or run for the video; install steps are copied from each README as text. Check each repo yourself before installing (the prompt in BUILD-PROMPT.md matches them to your subscriptions), and keep your paid plan until a tool works for you.

**The honest catch:** all ten cost hardware and setup time instead of a monthly fee, and the results may trail the paid plans. Models and voices are separate downloads, each with its own licence, which can differ from the app's.

**The check before cancelling:** Jan's README ("Minimum specs for a decent experience"): macOS 13.6+ with 8 GB RAM for 3B models, 16 GB for 7B, 32 GB for 13B; Windows 10+ "with GPU support for NVIDIA/AMD/Intel Arc". ComfyUI's README: "as low as 4GB vram + 8GB ram". Other READMEs give no minimum.

| Repo | Stands in for | Who it suits | Use case | Licence | Maker | Latest release (checked 16 Dec 2026) | Needs | Install step (from the README, not run) |
|---|---|---|---|---|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | ChatGPT for everyday questions | Anyone happy to start an app that downloads models | Drafting an email on your own computer | MIT | Ollama | v0.40.22, 5 Dec 2026 | A computer with enough memory for the model you pick; it also offers cloud models, which leave your computer | `curl -fsSL https://ollama.com/install.sh \| sh` (macOS, Linux), `irm https://ollama.com/install.ps1 \| iex` (Windows), or a manual download |
| [Jan](https://github.com/janhq/jan) | ChatGPT, in a desktop app | People who'd rather click than type commands | Chatting offline once a model is downloaded | Apache-2.0 (its LICENSE file says so; GitHub's licence label names none) | Menlo Research | v0.8.8, 28 Oct 2026 | Mac 8 GB for small models, 16 GB for the next size (README) | Download from jan.ai or GitHub Releases |
| [LibreChat](https://github.com/LibreChat-AI/LibreChat) | Several chat subscriptions in one app | A household or team that wants one login each | One self-hosted chat app with Ollama's models, or AI companies' models paid per use | MIT | LibreChat (LibreChat-AI) | tag v0.8.9 (no GitHub release object) | A computer or server you run it on; API keys cost money per use | Docker: the README lists "Docker Compose stacks for one-command setup" |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | ChatGPT, from a terminal | Tinkerers who want full control | Running a model, or a local OpenAI-compatible server, from typed commands | MIT | ggml-org (the ggml authors) | v1.2.0, 16 Dec 2026 | "A wide range of hardware" (README); no minimum given | `curl -LsSf https://llama.app/install.sh \| sh`, `irm https://llama.app/install.ps1 \| iex`, or pre-built binaries |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | An assistant's file uploads (asking about your own documents) | Students and anyone with lots of PDFs | Quizzing your own lecture notes, with sources shown | MIT | Mintplex Labs | v1.21.0, 11 Dec 2026 | Its built-in engine runs on CPU or GPU (README) | Desktop app (Mac, Windows, Linux) from anythingllm.com/download, or Docker |
| [Vane](https://github.com/ItzCrazyKns/Vane) (was Perplexica) | Perplexity | People who search to check facts | Web answers with links to sources | MIT | ItzCrazyKns | v1.12.2, 10 Apr 2026 | Docker; your Ollama models or a paid cloud model | `docker run -d -p 3000:3000 -v vane-data:/home/vane/data --name vane itzcrazykns1337/vane:latest` |
| [Aider](https://github.com/Aider-AI/aider) | GitHub Copilot | Coders happy in a terminal | Editing your own code and undoing a change | Apache-2.0 | Aider-AI | GitHub v0.86.0, 9 Aug 2025; PyPI 0.86.2, 12 Feb 2026. **Updates have slowed: last commit 22 May 2026** | Python; a local model or a paid model's API key | `python -m pip install aider-install` then `aider-install` |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Midjourney and paid picture or video makers | People who like tinkering with every setting | Making pictures and videos on your own graphics card | GPL-3.0 | Comfy Org | v0.49.0, 15 Dec 2026 | "As low as 4GB vram + 8GB ram" (README); optional paid API nodes | Desktop app, portable install, or manual install |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Otter, for transcripts (speech into text) | Anyone with meeting or interview audio | Turning a meeting's audio file into text | MIT | ggml-org (the ggml authors) | v1.9.6, 23 Nov 2026 | Works on the processor alone ("CPU-only inference"); runs OpenAI's open Whisper model | Build from source (`git clone`, then `cmake -B build` and `cmake --build build -j --config Release`) or Docker |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | ElevenLabs (text into speech) | Anyone who wants text spoken aloud locally | Turning an article into audio | GPL-3.0 (the engine; each voice has its own licence on its MODEL_CARD) | Open Home Foundation | v1.9.2, 15 Dec 2026. README: "looking for maintainers" | Runs locally; pick a voice and check its licence | `pip install piper-tts` |

**Left out, and why:** Continue (README: "no longer actively maintained and is read-only"); GPT4All, Fooocus and Stable Diffusion WebUI Forge (no recent updates); rhasspy/piper (archived; moved to OHF-Voice/piper1-gpl); Open WebUI (Open WebUI License, not an OSI open-source licence; free to self-host) and n8n (Sustainable Use License, not OSI; free to self-host); LM Studio (not open source).

**What the paid services are:** ChatGPT is OpenAI's AI assistant. Perplexity is an AI search service. GitHub Copilot is GitHub's AI coding helper. Midjourney is an AI picture service. Otter is a meeting-notes app. ElevenLabs makes AI voices from typed text. Check each one's own pricing page for today's price; none is quoted here.

Not affiliated with any project or company named here.
```
