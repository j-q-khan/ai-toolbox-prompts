# InvokeAI 7: is it for me? (facts checked 2026-12-22, InvokeAI's GitHub pages and Invoke's hardware page only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What it is
- InvokeAI 7.0.0 came out on GitHub on December 6, 2026; 7.0.1 (December 19) adds the MiniMax-H3-Image model.
- A free, open-source app (Apache 2.0) that makes images and video on your own computer. Each model you download has its own licence.
- New: a canvas written from scratch (layer groups, 16 blend modes, PSD export); canvas, settings, workflows and boards saved in one exportable file; a video panel with sound (MiniMax H3, experimental). Sign-in is now on by default (a networked server used to be open to anyone who found it).

## My computer
- [ ] Windows 10+, macOS 14+ or Linux.
- [ ] Nvidia: compute capability 7.5 or newer, and a driver from the R580 series or newer. GTX 9xx and 10xx cards and the Titan V are not supported.
- [ ] AMD: through ROCm 10 on Windows and Linux. Intel Arc: supported on Windows and Linux.
- [ ] Mac: any Apple Silicon Mac works; 16 GB of memory or more is recommended.
- [ ] Enough graphics memory for my models (Invoke's rough guide): SDXL 8 GB, FLUX.1 10 GB, MiniMax-H3-Image 24 GB. Smaller cards often still work, slower.

## Upgrading from version 6
- [ ] I install version 7 into a new, empty folder with the Invoke Launcher, so version 6 keeps working (the database upgrade is one-way).
- [ ] I'm ready to make an administrator account on first launch (sign-in is on by default; multiuser: false in invokeai.yaml turns it off).
- [ ] Python 3.12: the launcher handles it.

## Is it worth it for me?
- [ ] I edit pictures, not only make them, or run Invoke on a network: upgrade.
- [ ] I only type a prompt and save the picture: version 6 still does that.
- [ ] I come from ComfyUI: Invoke's README links a migration guide.
- [ ] I don't expect a hosted version: the hosted Invoke.ai platform has shut down.
