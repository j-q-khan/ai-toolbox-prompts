# Rent a GPU for AI, Part 3: Runpod vs Vast.ai, prices, setup and which one to pick

Files for the video "RunPod vs Vast.ai: Prices, Setup and Which One to Pick". Facts checked 13 December 2026 from Runpod's and Vast.ai's own pages, Vast.ai's public offers listing, and the repos named below. Nothing here was run for the video.

- `runpod-vs-vast-ai.md`: the comparison table: the same cards priced on both (with the date, time and page), the differences that decide it in each maker's words (interruptible machines, data fees, stopped disks, setup, credit and refunds, the $0 balance rule), who should pick which, and the stop-paying steps.
- `BUILD-PROMPT.md`: a prompt for Claude Code (or any assistant that can run commands on your computer). It asks you to type in Runpod's two prices from its pricing page, reads Vast.ai's public offers listing for the card you pick (no account, no key) and writes today's table. It rents nothing and never asks for a key.

Prices when checked (13 December 2026, per hour, one GPU): RTX 4090 on Runpod $0.34 (Community Cloud) or $0.89 (Secure Cloud); on Vast.ai, the cheapest single RTX 4090 (24 GB) offer from verified hosts, on-demand, moved between about $0.30 and $0.40 that morning (10:16 to 11:14 UTC), with a median of about $0.44 to $0.47. Vast.ai's hosts set their own prices, so they move all day: check before you rent.

The one rule, on both: save your files, then delete the machine with the trash icon (Terminate on Runpod, Destroy on Vast.ai). A stopped machine still pays for its disk.

Open-source tools mentioned (licences checked 13 December 2026):
- SkyPilot (Apache 2.0): https://github.com/skypilot-org/skypilot
- dstack (MPL-2.0): https://github.com/dstackai/dstack
- ComfyUI (GPL-3.0): https://github.com/Comfy-Org/ComfyUI
- Ollama (MIT): https://github.com/ollama/ollama
- vLLM (Apache 2.0): https://github.com/vllm-project/vllm

Not affiliated with Runpod, Vast.ai, NVIDIA, Comfy Org, SkyPilot, dstack, Ollama or vLLM. No referral links.
