# Rent a GPU for AI, Part 2: rent a GPU on Vast.ai, open ComfyUI, then stop paying

Files for the video "Vast.ai Tutorial: Rent a GPU for AI, Step by Step". Facts checked 13 December 2026 from Vast.ai's own docs and its public offers listing, and the repos named below. Nothing here was run for the video.

- `vast-ai-offer-checklist.md`: every click from Add Credit to Destroy, how to check an offer (VRAM, the price hover and bandwidth, reliability, the datacenter label), the prices when checked, the missing-models fix, and what a stopped instance still costs.
- `BUILD-PROMPT.md`: a prompt for Claude Code (or any assistant that can run commands on your computer). It reads Vast.ai's public offers listing for the card you pick (no account, no key), makes a cost sheet from your own numbers, and copies the checklist. It rents nothing and never asks for a Vast.ai key.

Prices when checked (Vast.ai's public offers listing, 13 December 2026, 10:16 UTC; single GPU, verified hosts, on-demand): an RTX 4090 (24 GB) was listed from about $0.40 an hour, with a median of about $0.46 (47 offers). The hourly figure includes the GPU and your disk; bandwidth is charged on top, per TB, at the host's own rate. Hosts set their own prices, so check before you rent.

The one rule: Stop, then Destroy, every time. A stopped instance still bills for its disk.

Open-source tools mentioned (licences checked 13 December 2026):
- ComfyUI (GPL-3.0): https://github.com/Comfy-Org/ComfyUI
- Jupyter Notebook (BSD-3-Clause): https://github.com/jupyter/notebook
- vast-cli, Vast.ai's command-line tool (MIT): https://github.com/vast-ai/vast-cli
- Ollama (MIT): https://github.com/ollama/ollama
- vLLM (Apache 2.0): https://github.com/vllm-project/vllm
- kohya_ss (Apache 2.0): https://github.com/bmaltais/kohya_ss

Vast.ai's ComfyUI template is Vast.ai's own (built from https://github.com/vast-ai/base-image); it isn't listed above because its repo states no recognised licence.

Not affiliated with Vast.ai, Runpod, Comfy Org, NVIDIA, Project Jupyter, Ollama, vLLM, kohya_ss or Stability AI. No referral links.
