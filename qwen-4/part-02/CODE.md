# Full code: Qwen Local Setup: Run Qwen 4 with Ollama, LM Studio or llama.cpp

This video's file, written from Ollama's, LM Studio's, llama.cpp's and ggml-org's docs (checked 2026-12-11), not run. Also in `guide/qwen-4-github/part-02/`.

### 1. qwen-4-local-setup-checklist.md
```
# Run Qwen 4 locally: setup checklist (from the docs, checked 2026-12-11)

Part 2 of the Qwen 4: Local vs Cloud series. Every command below is copied from the maker's own page, checked on 11 December 2026. Nothing here was run for the video. Commands and versions change, so if a line fails, check the page named next to it.

To keep a copy: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Check your memory first

- [ ] Find your computer's total memory (RAM). Windows: Task Manager, Performance, Memory. Mac: Apple menu, About This Mac, Memory. Or the build prompt in this folder finds it for you with read-only commands.
- [ ] Hold it up against each app's own figure. Qwen publishes no memory figure of its own.
  - LM Studio: "To run the smallest Qwen4, you need at least 22 GB of RAM." It lists the model at 21.50 GB. (https://lmstudio.ai/models/qwen4)
  - Ollama: the `qwen4` download is 36GB - 37GB. (https://ollama.com/library/qwen4/tags)
  - llama.cpp with ggml-org's Q4_K_M copy: the three files total about 32.9 GB (our sum of the file sizes on https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF).
- [ ] Under 22 GB? Skip to section 5.
- [ ] Download only from Qwen's own Hugging Face page (https://huggingface.co/Qwen), your app's own library, or the llama.cpp team's page (ggml-org). Skip unofficial re-uploads.

## 2. Route A: Ollama (free, open source, MIT)

- [ ] Install, from Ollama's README (https://github.com/ollama/ollama):
  - Windows, in PowerShell: `irm https://ollama.com/install.ps1 | iex` (or the installer: https://ollama.com/download/OllamaSetup.exe)
  - Mac, in Terminal: `curl -fsSL https://ollama.com/install.sh | sh` (or the app: https://ollama.com/download/Ollama.dmg)
  - Linux: `curl -fsSL https://ollama.com/install.sh | sh`
- [ ] Qwen 4 arrived in Ollama v0.40.21 (4 December 2026: "Alibaba's new Qwen4-35B-A3B is now available."). If you installed Ollama before that date, update it first.
- [ ] Open a terminal (PowerShell on Windows, Terminal on a Mac) and run, from https://ollama.com/library/qwen4:

~~~
ollama run qwen4
~~~

- [ ] It downloads the model first (36GB - 37GB), then you can chat in the same window ("Run and chat with", Ollama's README).
- [ ] Optional, also on that page: `ollama launch claude --model qwen4` starts Claude Code on Qwen 4 (see the Claude Code with Ollama video: https://youtu.be/jmcmIYSXE2I).

## 3. Route B: LM Studio (a desktop app, not open source: "terms of use")

- [ ] Check LM Studio's system requirements (https://lmstudio.ai/docs/app/system-requirements):
  - Mac: "Apple Silicon (M1/M2/M3/M4)", macOS "14.0 or newer". Intel Macs aren't supported.
  - Windows: x64 needs "AVX2 instruction set support", or ARM (Snapdragon X Elite). "At least 16GB of RAM is recommended."
  - Linux: "Ubuntu 20.04 or newer", AppImage.
- [ ] Download from https://lmstudio.ai/download and install.
- [ ] Open the Discover tab: Ctrl + 2 on Windows or Linux, ⌘ + 2 on a Mac.
- [ ] Search for:

~~~
qwen/qwen4-35b-a3b
~~~

- [ ] Pick a 4-bit option. LM Studio's docs: "Choose a 4-bit option or higher if your machine is capable enough for running it."
- [ ] Go to the Chat tab, open the model loader, choose the Qwen 4 model you downloaded, and type a question.

## 4. Route C: llama.cpp (free, open source, MIT)

- [ ] Install, from the llama.cpp README Quick start (https://github.com/ggml-org/llama.cpp):
  - Mac or Linux, in Terminal: `curl -LsSf https://llama.app/install.sh | sh`
  - Windows, in PowerShell: `irm https://llama.app/install.ps1 | iex`
  - Or the app and other options: https://llama.app
- [ ] Use a recent build: ggml-org's page says it "Requires a llama.cpp build with `qwen4_moe` support". The latest release was v1.1.1 (4 December 2026) when checked.
- [ ] Run the line printed on ggml-org's Qwen 4 page (https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF):

~~~
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF
~~~

- [ ] With no quant tag, `-hf` picks Q4_K_M ("default to Q4_K_M", llama.cpp server docs), which this repo holds. It also fetches the vision file (mmproj, about 0.6 GB) unless you add `--no-mmproj` (llama.cpp server docs). The Hugging Face blog's `:Q6_K` line names a file this repo doesn't hold, so don't use it.
- [ ] Open http://127.0.0.1:9931 in your browser. The server "by default listens on `127.0.0.1:9931`" and "You can visit the web front end at the same url": that's Llama Chat, the built-in chat app.

## 5. Too small for Qwen 4?

- [ ] Qwen3.5-9B (Qwen's own, Apache 2.0). Ollama lists `qwen3.5:9b` at 6.6GB - 7.6GB (https://ollama.com/library/qwen3.5/tags):

~~~
ollama run qwen3.5:9b
~~~

- [ ] Or use Qwen in the cloud: Part 3 of this series covers the key and the prices.

## 6. Open-source extras

- [ ] Open WebUI, a chat page in your browser that works with Ollama: https://github.com/open-webui/open-webui. Its licence (clause 4) forbids removing the "Open WebUI" branding unless your deployment has 50 or fewer end users in any 30 days (or you have written permission or an enterprise licence). Fine for personal use.
- [ ] Jan, "an open source alternative to ChatGPT that runs 100% offline on your computer" (Apache 2.0): https://github.com/janhq/jan
- [ ] LocalAI, runs open models for text, images and voice on your own hardware (MIT): https://github.com/mudler/LocalAI

Sources: github.com/ollama/ollama ; ollama.com/library/qwen4 ; ollama.com/library/qwen4/tags ; ollama.com/library/qwen3.5/tags ; github.com/ollama/ollama/releases/tag/v0.40.21 ; lmstudio.ai/models/qwen4 ; lmstudio.ai/download ; lmstudio.ai/docs/app/system-requirements ; lmstudio.ai/docs/app/basics/download-model ; lmstudio.ai/docs/app/basics ; github.com/ggml-org/llama.cpp ; github.com/ggml-org/llama.cpp/tree/master/tools/server ; huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF ; github.com/open-webui/open-webui ; github.com/janhq/jan ; github.com/mudler/LocalAI
```
