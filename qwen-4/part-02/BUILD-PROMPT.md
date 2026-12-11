# Claude build prompt: Qwen Local Setup: Run Qwen 4 with Ollama, LM Studio or llama.cpp

Part 2 of the Qwen 4: Local vs Cloud series. Copy everything below the line into Claude Code or another A.I. assistant that can run commands on your computer.

What it does: checks your memory and system (read-only), tells you which Qwen fits and which of the three routes (Ollama, LM Studio, llama.cpp) suits your computer, and prints that route's commands exactly as the setup checklist gives them, for you to run yourself.
What you need: Claude Code or a similar assistant. Nothing else.
Safety: read-only commands only; it installs, downloads and runs nothing, and sends your hardware details nowhere.

---

Use this in Claude Code or any A.I. assistant that can run commands on your computer. It only looks: it checks my memory and system and tells me which Qwen and which setup route fit. It installs, downloads and runs nothing. Written from the pages in the checklist's Sources, checked 2026-12-11. Nothing here was run for the video.

Goal: tell me which Qwen to run locally and which of three routes to use (Ollama, LM Studio or llama.cpp), then print that route's commands for me to run myself.
Steps, in order:
1. Find my operating system, and on Windows whether the processor is x64 or ARM; on a Mac, whether it's Apple Silicon or Intel. Read-only.
2. Find my total RAM, read-only. Windows (PowerShell): (Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory. Mac: sysctl -n hw.memsize. Linux: free -b. Convert to GB and tell me the number.
3. Check whether Ollama or llama.cpp is already installed, read-only: on Windows, Get-Command ollama, llama -ErrorAction SilentlyContinue; on a Mac or Linux, command -v ollama llama. Don't start or update anything.
4. Pick my Qwen, and say whose figure each number is (Qwen gives none of its own):
   - 22 GB of RAM or more: Qwen4-35B-A3B. LM Studio says "at least 22 GB of RAM" (it lists the model at 21.50 GB); Ollama's qwen4 download is 36-37 GB; ggml-org's Q4_K_M files for llama.cpp total about 32.9 GB.
   - Under 22 GB: Qwen3.5-9B. Ollama lists qwen3.5:9b at 6.6-7.6 GB.
   - If the numbers are close, tell me it's tight and that Qwen in the cloud (Part 3 of the series) is the other way.
5. Pick my route, and tell me why in one sentence. Then compare my RAM with that route's own figure from step 4 (Ollama 36-37 GB download, LM Studio at least 22 GB of RAM, llama.cpp's Q4_K_M files about 32.9 GB), and if my RAM is below it, say it's tight and offer Qwen3.5-9B or another route instead. These are download sizes and app minimums, not a promise that it runs well:
   - Ollama for the fewest steps.
   - LM Studio if I'd rather click than type, but only on an Apple Silicon Mac with macOS 14.0 or newer, or a Windows PC (x64 needs AVX2 support, or ARM), or Ubuntu 20.04 or newer. It isn't open source ("terms of use"). On an Intel Mac, say LM Studio doesn't support it.
   - llama.cpp for the most control, or if I want a chat page in my browser.
6. Print my route's commands, exactly as here, and tell me to run them myself:
   - Ollama. Install: Windows PowerShell `irm https://ollama.com/install.ps1 | iex`; Mac or Linux `curl -fsSL https://ollama.com/install.sh | sh`. Then `ollama run qwen4` (or `ollama run qwen3.5:9b` under 22 GB). Qwen 4 was added in Ollama v0.40.21 (4 December 2026); if Ollama was installed before then, tell me to update it first.
   - LM Studio. Download from https://lmstudio.ai/download. Open the Discover tab (Ctrl + 2, or ⌘ + 2 on a Mac), search qwen/qwen4-35b-a3b, pick a 4-bit option, then go to the Chat tab, open the model loader and choose it.
   - llama.cpp. Install: Mac or Linux `curl -LsSf https://llama.app/install.sh | sh`; Windows PowerShell `irm https://llama.app/install.ps1 | iex`. Then `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF` and open http://127.0.0.1:9931 in my browser for Llama Chat. Never suggest the `:Q6_K` tag: that file isn't in the repo.
7. Tell me to download only from Qwen's own Hugging Face page, my app's own library, or ggml-org, and to skip unofficial re-uploads.
Safety: run only the read-only commands in steps 1 to 3. Don't install, download, pull, serve or run any model or app, don't change any setting, and don't send my hardware details anywhere.
Output: my RAM, my system, my Qwen pick with whose figures, my route and why, and the commands for that route, for me to run.
