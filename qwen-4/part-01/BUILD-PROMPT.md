# Claude build prompt: Qwen 4 Explained: What's New and Which Size to Pick

Part 1 of the Qwen 4: Local vs Cloud series. Copy everything below the line into Claude Code or another A.I. assistant that can run commands on your computer.

What it does: checks how much memory your computer has (read-only) and tells you which line of the "Which Qwen should I run?" chooser you're on, with the one official download page to use.
What you need: Claude Code or a similar assistant. Nothing else.
Safety: read-only commands only; it installs, downloads and changes nothing, and sends your hardware details nowhere.

---

Use this in Claude Code or any A.I. assistant that can run commands on your computer. It only looks: it checks how much memory your computer has and tells you which line of the chooser you're on. It installs and downloads nothing. Written from the pages in Sources, checked 2026-12-11. Nothing here was run for the video.

Goal: tell me which Qwen to run on this computer, using the "Which Qwen should I run?" chooser in step 4.
Steps, in order:
1. Find out my operating system.
2. Find my total RAM, read-only. Windows (PowerShell): (Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory. Mac: sysctl -n hw.memsize. Linux: free -b. Convert to GB and tell me the number.
3. Find my graphics card and its memory, read-only. Windows: Get-CimInstance Win32_VideoController | Select-Object Name, AdapterRAM (AdapterRAM often shows at most 4 GB, so if it says 4 GB, tell me to check Task Manager, Performance, GPU, Dedicated GPU memory). NVIDIA on any system: nvidia-smi --query-gpu=name,memory.total --format=csv. On a Mac, say that memory is shared (unified), so the RAM number is the one that counts.
4. Pick my line from the chooser: under 22 GB, Qwen3.5-4B or 9B (Ollama lists 3.3-4.0 GB and 6.6-7.6 GB); 22 to 24 GB, tight: Unsloth's 3-bit (17-19 GB) or Qwen3.5-9B; 24 GB or more, Qwen4-35B-A3B at 4-bit (Unsloth 21-25 GB at 4-bit, counting RAM plus VRAM or unified memory; LM Studio at least 22 GB; Ollama's default download 36-37 GB); smaller than that, or I want Qwen4-Max, the cloud. Say whose figure each number is, and that Qwen gives none of its own.
5. Tell me the official download page for my pick: https://huggingface.co/Qwen/Qwen4-35B-A3B or https://huggingface.co/Qwen/Qwen3.5-9B or https://huggingface.co/Qwen/Qwen3.5-4B, or my app's own library page (https://ollama.com/library/qwen4, https://lmstudio.ai/models/qwen4).
Safety: run only the read-only commands above. Don't install, download, pull or run any model or app, don't change any setting, and don't send my hardware details anywhere.
Output: my RAM, my graphics memory (or "shared, Mac"), my line in the chooser, and the one download page to use.
