# Rent a GPU for AI, Part 1: run ComfyUI on a rented Runpod GPU, then stop paying

Files for the video "RunPod Tutorial: Run ComfyUI on a Rented GPU (and Stop Paying When You're Done)". Facts checked 13 December 2026 from Runpod's own pricing page and docs, ComfyUI's template repo and the template's own README. Nothing here was run for the video.

- `runpod-comfyui-checklist.md`: every click from adding credit to Terminate, the prices when checked, what a stopped pod still costs, and the safety nets.
- `BUILD-PROMPT.md`: a prompt for Claude Code (or any assistant that can run commands on your computer). It makes a strong ComfyUI password, a cost sheet from your own numbers, and copies the checklist. It rents nothing and never asks for a Runpod key.

Prices when checked (runpod.io/pricing, page "Updated December 11, 2026"): an RTX 4090 (24 GB VRAM) was $0.34 an hour on Community Cloud and $0.89 an hour on Secure Cloud. A stopped pod's volume disk was $0.20 per GB a month. Prices change: check the page before you rent.

The one rule: Stop, then Terminate, every time. A stopped pod still bills for its volume disk.

Open-source tools mentioned (licences checked 13 December 2026):
- ComfyUI (GPL-3.0): https://github.com/Comfy-Org/ComfyUI
- ComfyUI-Manager (GPL-3.0): https://github.com/Comfy-Org/ComfyUI-Manager
- worker-comfyui, Runpod's serverless ComfyUI worker (AGPL-3.0): https://github.com/runpod-workers/worker-comfyui
- runpodctl, Runpod's command-line tool (GPL-3.0): https://github.com/runpod/runpodctl
- AI Toolkit by Ostris (MIT): https://github.com/ostris/ai-toolkit
- diffusers by Hugging Face (Apache 2.0): https://github.com/huggingface/diffusers
- ComfyUI-RunpodDirect by Madiator2011Work (GPL-3.0), the "Download to Pod" add-on in Runpod's template: https://github.com/Madiator2011Work/ComfyUI-RunpodDirect

Not affiliated with Runpod, Comfy Org, Stability AI, NVIDIA, Ostris, Hugging Face, Madiator2011Work or Vast.ai. No referral links.
