Paste this into Claude Code on the spare machine or virtual machine you'll use for NVIDIA NOCA, never the computer with your real accounts. It walks you through NVIDIA's Quickstart one stage at a time; it explains each command before it runs and changes nothing without your OK. It was written from NVIDIA's docs, checked 2026-12-24. Nothing here was run for the video.

Goal: help me install NVIDIA NOCA on this machine by following NVIDIA's Quickstart page (https://docs.nvidia.com/noca/latest/docs/quickstart.md) and Platform Requirements page (https://docs.nvidia.com/noca/latest/docs/quickstart/requirements.md), stage by stage, up to the Quickstart's look-only first task.
Steps, in order:
1. Look first. Tell me which path this is (Linux, macOS on Apple Silicon, or Ubuntu in WSL2) and check it against the requirements page: systemd, Docker with a unix:// socket (docker info, docker ps), cosign, lsof, and multipass only if a NOCA-built virtual machine will be the target. Install nothing yet.
2. Ask me whether this machine, or the target, holds my real accounts, banking or passwords; don't search for them. NVIDIA's blog says "The agent inherits the target account's permissions.", so if it does, stop and recommend a spare machine or a virtual machine.
3. Work through the Quickstart's stages in its order: install, gateway, model routes, target, sandbox, first task. Use the commands exactly as the page gives them. Before each command, tell me what it does and wait for my OK. Keep the same terminal open throughout, as the page says.
4. Version tag: show me the latest release on https://github.com/NVIDIA/NOCA/releases next to the page's example tag (v0.0.1) and let me choose.
5. Before the install line, download install.sh to a file and show it to me; don't pipe anything into a shell until I've looked at it and said OK.
6. When the page asks for my API key, let me type it myself at the read prompt; never print, save or repeat the key.
7. Never add --skip-image-verification or --approve-tools. If a step fails, open NVIDIA's Diagnostics page (https://docs.nvidia.com/noca/latest/docs/docs/diagnostics.md), tell me what it says for that symptom, and suggest only its checks.
8. Run only the Quickstart's look-only first task, with approvals on, and show me noca task status and noca task result when it finishes.
Output: after each stage, one line saying what's done and what's next; at the end, the task result and the Quickstart's cleanup commands (noca sandbox destroy, noca vm destroy), which you run only if I ask.
