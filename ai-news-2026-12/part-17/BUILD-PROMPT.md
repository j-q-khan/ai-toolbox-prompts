# Claude build prompt: AI News December 2026: InvokeAI 7

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether InvokeAI 7 fits your computer and the pictures you make, using only InvokeAI's own GitHub pages and Invoke's hardware page as of 2026-12-22. Nothing here was downloaded, installed or run for the video.

Goal: help me decide whether to install or upgrade to InvokeAI 7, and how to do it safely.
Facts from the makers' pages, checked 2026-12-22 (they change, so tell me to check InvokeAI's release notes and Invoke's hardware page first):
- InvokeAI 7.0.0 came out on GitHub on December 6, 2026; 7.0.1 on December 19 adds the MiniMax-H3-Image model. It is free, open-source software under the Apache 2.0 licence that runs on your own computer; each model you download has its own licence. The hosted Invoke.ai service has shut down.
- New in 7: a canvas written from scratch (layer groups, 16 blend modes, PSD export); one autosaved, exportable file per piece of work (canvas, settings, workflows, boards); a video panel with sound (MiniMax H3, marked experimental). Sign-in is now on by default; before, an Invoke server reachable from the network was open to anyone who found it. Boards can be shared by role (Viewer, Contributor, Editor, Owner).
- Upgrading: the database migration is one-way, and a v7 database no longer works with v6. Install v7 into a new, empty folder to keep v6 working. Sign-in is on by default; the first launch makes an administrator account; multiuser: false in invokeai.yaml turns it off. It needs Python 3.12, which the Invoke Launcher handles.
- Hardware (Invoke's page, updated November 27, 2026): Windows 10+, macOS 14+, Linux. Nvidia cards need compute capability 7.5 or newer and an R580-series driver or newer; GTX 9xx and 10xx cards and the Titan V are not supported. AMD through ROCm 10 on Windows and Linux; Intel Arc supported; all Apple Silicon Macs work, 16GB+ memory recommended. Rough minimums: SDXL 8GB graphics memory and 16GB RAM; FLUX.1 10GB and 32GB; MiniMax-H3-Image 24GB and 64GB (smaller cards often still work, slower).
Steps, in order:
1. Ask me three questions, one at a time: my graphics card and its memory (or my Mac and its memory), my operating system, and whether I use InvokeAI 6 or another app today.
2. Tell me plainly whether my hardware is supported, and which model families fit its memory.
3. If I use version 6, walk me through installing 7 into a new, empty folder with the Invoke Launcher, and say what the first launch will ask.
4. Tell me whether the new features match the pictures I make, or whether version 6 is enough.
Safety: don't ask for passwords, keys or account details. Only the facts above; say "Invoke says" when you quote them.
Output: your three questions first; after my answers, a short verdict: install, upgrade, wait or skip, and my first steps.
