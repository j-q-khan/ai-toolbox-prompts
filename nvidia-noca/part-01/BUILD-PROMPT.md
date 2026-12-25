Paste this into Claude Code on the spare machine or virtual machine you might use for NVIDIA NOCA. It only looks: it checks that machine against NVIDIA's Platform Requirements page and changes nothing. It was written from NVIDIA's docs, checked 2026-12-24. Nothing here was run for the video.

Goal: tell me whether this machine is ready to be a NOCA operator host or target, according to NVIDIA's Platform Requirements page (https://docs.nvidia.com/noca/latest/docs/quickstart/requirements.md), and what's missing.
Steps, in order:
1. Look only. Install nothing, change no setting, start no service, and download nothing. Before each command, tell me what it does and wait for my OK.
2. Check the operating system and CPU type against the page: Linux (amd64 or arm64) with a systemd user manager, macOS on Apple Silicon, or Windows only through WSL2 with systemd enabled.
3. Check whether Docker is installed and running (docker info, docker ps), and whether its endpoint is a unix:// socket, as the page requires.
4. Check whether cosign and lsof are on the PATH, and whether multipass is installed (needed only for NOCA-managed virtual machines).
5. If this machine would be the target on Linux, tell me whether the desktop session is X11 or Wayland; the page says Wayland capture and input are not supported.
6. Ask me whether this machine holds my real accounts, banking or passwords; don't search for them. NVIDIA's blog says "The agent inherits the target account's permissions.", so if it does, recommend a spare machine or a virtual machine instead.
7. Don't run the NOCA installer, don't pipe any script into a shell, and never suggest --skip-image-verification or --approve-tools.
Output: one short table (requirement, what you found, ready or missing) and the one thing to fix first.
